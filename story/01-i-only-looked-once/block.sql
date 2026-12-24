-- Each stage is inspectable on the same connection. Run once per fixture.
CREATE TEMP TABLE embedded AS
SELECT t.pos, e.feature, e.value + p.value AS value
FROM input_token AS t
JOIN token_embedding AS e ON e.token = t.token
JOIN position_embedding AS p ON p.pos = t.pos AND p.feature = e.feature;

CREATE TEMP TABLE qkv AS
SELECT w.layer, x.pos, w.dst AS feature, SUM(x.value * w.value) AS value
FROM embedded AS x
JOIN weight AS w ON w.src = x.feature AND w.layer IN ('q', 'k', 'v')
GROUP BY w.layer, x.pos, w.dst;

-- The mask excludes future keys before softmax, equivalent to logits of -∞.
CREATE TEMP TABLE attention_score AS
SELECT q.pos AS query_pos, k.pos AS key_pos,
       SUM(q.value * k.value) AS dot,
       SUM(q.value * k.value) / sqrt(p.key_width) AS score
FROM qkv AS q
JOIN qkv AS k ON k.layer = 'k' AND k.feature = q.feature AND k.pos <= q.pos
CROSS JOIN block_parameter AS p
WHERE q.layer = 'q'
GROUP BY q.pos, k.pos;

CREATE TEMP TABLE attention AS
WITH shifted AS (
  SELECT *, exp(score - MAX(score) OVER (PARTITION BY query_pos)) AS numerator
  FROM attention_score
)
SELECT *, numerator / SUM(numerator) OVER (PARTITION BY query_pos) AS weight
FROM shifted;

CREATE TEMP TABLE context AS
SELECT a.query_pos AS pos, v.feature, SUM(a.weight * v.value) AS value
FROM attention AS a
JOIN qkv AS v ON v.layer = 'v' AND v.pos = a.key_pos
GROUP BY a.query_pos, v.feature;

CREATE TEMP TABLE projected AS
SELECT c.pos, w.dst AS feature, SUM(c.value * w.value) AS value
FROM context AS c JOIN weight AS w ON w.layer = 'o' AND w.src = c.feature
GROUP BY c.pos, w.dst;

CREATE TEMP TABLE residual1 AS
SELECT x.pos, x.feature, x.value + y.value AS value
FROM embedded AS x JOIN projected AS y USING (pos, feature);

-- LayerNorm takes the population variance over the features of each token.
CREATE TEMP TABLE norm1 AS
WITH centered AS (
  SELECT *, value - AVG(value) OVER (PARTITION BY pos) AS delta FROM residual1
)
SELECT c.pos, c.feature,
       n.gain * c.delta / sqrt(AVG(c.delta * c.delta) OVER (PARTITION BY c.pos)
                               + p.epsilon) + n.shift AS value
FROM centered AS c
JOIN norm_parameter AS n ON n.stage = 1 AND n.feature = c.feature
CROSS JOIN block_parameter AS p;

CREATE TEMP TABLE ff_up AS
SELECT x.pos, w.dst AS feature, SUM(x.value * w.value) + b.value AS value
FROM norm1 AS x
JOIN weight AS w ON w.layer = 'up' AND w.src = x.feature
JOIN bias AS b ON b.layer = w.layer AND b.feature = w.dst
GROUP BY x.pos, w.dst;

CREATE TEMP TABLE ff_relu AS
SELECT pos, feature, MAX(0.0, value) AS value FROM ff_up;

CREATE TEMP TABLE ff_down AS
SELECT x.pos, w.dst AS feature, SUM(x.value * w.value) + b.value AS value
FROM ff_relu AS x
JOIN weight AS w ON w.layer = 'down' AND w.src = x.feature
JOIN bias AS b ON b.layer = w.layer AND b.feature = w.dst
GROUP BY x.pos, w.dst;

CREATE TEMP TABLE residual2 AS
SELECT x.pos, x.feature, x.value + y.value AS value
FROM norm1 AS x JOIN ff_down AS y USING (pos, feature);

CREATE TEMP TABLE block_output AS
WITH centered AS (
  SELECT *, value - AVG(value) OVER (PARTITION BY pos) AS delta FROM residual2
)
SELECT c.pos, c.feature,
       n.gain * c.delta / sqrt(AVG(c.delta * c.delta) OVER (PARTITION BY c.pos)
                               + p.epsilon) + n.shift AS value
FROM centered AS c
JOIN norm_parameter AS n ON n.stage = 2 AND n.feature = c.feature
CROSS JOIN block_parameter AS p;
