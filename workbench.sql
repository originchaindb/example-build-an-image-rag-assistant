-- Build an image RAG assistant
-- Run each statement separately in a fresh development database.

CREATE TABLE unishop.lamps (id TEXT PRIMARY KEY, finish TEXT, caption TEXT);

INSERT INTO unishop.lamps VALUES ('Arc', 'Brass', 'Brass lamp on shelf seven'), ('Beam', 'Silver', 'Silver lamp on shelf two'), ('Stem', 'Copper', 'Copper lamp on shelf four');

SELECT id, finish
FROM unishop.lamps
ORDER BY id;

SELECT id, caption
FROM unishop.lamps
WHERE id = 'Arc';
