-- Positions and feature indices are zero-based. Vectors are rows.
CREATE TABLE input_token (pos INTEGER PRIMARY KEY, token TEXT NOT NULL);
INSERT INTO input_token VALUES (0,'A'), (1,'B'), (2,'C');

CREATE TABLE token_embedding (
  token TEXT, feature INTEGER, value REAL, PRIMARY KEY (token, feature)
);
INSERT INTO token_embedding VALUES
  ('A',0,1), ('A',1,0), ('A',2,0), ('A',3,0),
  ('B',0,0), ('B',1,1), ('B',2,0), ('B',3,0),
  ('C',0,1), ('C',1,0), ('C',2,0), ('C',3,1);

CREATE TABLE position_embedding (
  pos INTEGER, feature INTEGER, value REAL, PRIMARY KEY (pos, feature)
);
INSERT INTO position_embedding VALUES
  (0,0,0), (0,1,0), (0,2,1), (0,3,0),
  (1,0,0), (1,1,0), (1,2,0), (1,3,1),
  (2,0,0), (2,1,1), (2,2,0), (2,3,0);

-- Weight coordinates are (input feature, output feature). Omitted entries are zero.
CREATE TABLE weight (
  layer TEXT, src INTEGER, dst INTEGER, value REAL, PRIMARY KEY (layer, src, dst)
);
INSERT INTO weight VALUES
  ('q',0,0,1), ('q',1,1,1), ('q',1,2,1), ('q',2,2,1), ('q',3,3,1),
  ('k',0,0,1), ('k',0,1,1), ('k',1,1,1), ('k',2,2,1), ('k',2,3,1), ('k',3,3,1),
  ('v',0,0,1), ('v',0,3,-1), ('v',1,1,2), ('v',2,2,1), ('v',3,3,1),
  ('o',0,0,1), ('o',1,1,1), ('o',2,0,1), ('o',2,2,1), ('o',3,3,0.5),
  ('up',0,0,1), ('up',2,0,-1), ('up',1,1,1), ('up',2,2,1),
  ('up',3,3,1), ('up',0,4,0.5), ('up',1,4,0.5),
  ('down',0,0,1), ('down',1,1,1), ('down',2,2,1), ('down',3,3,1),
  ('down',4,0,0.5), ('down',4,3,-0.5);

CREATE TABLE bias (
  layer TEXT, feature INTEGER, value REAL, PRIMARY KEY (layer, feature)
);
INSERT INTO bias VALUES
  ('up',0,0.25), ('up',1,-0.25), ('up',2,0), ('up',3,0), ('up',4,0.25),
  ('down',0,0), ('down',1,0.25), ('down',2,-0.25), ('down',3,0);

CREATE TABLE norm_parameter (
  stage INTEGER, feature INTEGER, gain REAL, shift REAL, PRIMARY KEY (stage, feature)
);
INSERT INTO norm_parameter VALUES
  (1,0,1,0), (1,1,1,0), (1,2,0.5,0.25), (1,3,1,0),
  (2,0,1,0), (2,1,1.5,0), (2,2,1,0), (2,3,1,-0.25);

CREATE TABLE block_parameter (key_width INTEGER NOT NULL, epsilon REAL NOT NULL);
INSERT INTO block_parameter VALUES (4, 1e-5);
