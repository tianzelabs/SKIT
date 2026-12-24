.bail on
.read fixture.sql
.read block.sql
.headers on
.mode column
SELECT a.key_pos, t.token, a.dot, a.score, a.numerator, a.weight
FROM attention AS a JOIN input_token AS t ON t.pos = a.key_pos
WHERE a.query_pos = 1
ORDER BY a.key_pos;
