// Which steps have no argument behind them?
MATCH (s:Step) WHERE s.layer <> 'others' AND NOT (:Argument)-[:SUPPORTS]->(s)
RETURN s.id AS id, s.name AS name ORDER BY id;

// Where do the readings differ?
MATCH (s:Step)-[:HAS_ROUTE]->(r:Route) WHERE size(r.readings) < 4
RETURN s.id AS step, r.by AS route, r.readings AS readings ORDER BY step;

// The hinge: its needs, and the verses behind each of them.
MATCH (:Step {id:'Q24'})-[:HAS_ROUTE]->(:Route)-[:NEEDS]->(s:Step)
OPTIONAL MATCH (s)<-[:SUPPORTS]-(a:Argument)-[:CITES]->(v:Verse)
RETURN s.id AS id, s.name AS name, count(DISTINCT a) AS arguments, count(DISTINCT v) AS verses;

// Verses that carry arguments for the most different steps.
MATCH (v:Verse)<-[:CITES]-(:Argument)-[:SUPPORTS]->(s:Step)
RETURN v.id AS verse, count(DISTINCT s) AS steps, collect(DISTINCT s.id) AS which ORDER BY steps DESC, verse LIMIT 8;
