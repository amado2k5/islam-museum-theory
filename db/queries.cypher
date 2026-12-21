// Which steps have no extracted argument behind them (asserted by the model, not yet shown from the sources)?
MATCH (s:Step) WHERE s.layer <> 'others' AND NOT (:Argument)-[:SUPPORTS]->(s)
RETURN s.id AS id, s.name AS name ORDER BY id;

// Which verses carry arguments for the most different steps?
MATCH (v:Verse)<-[:CITES]-(:Argument)-[:SUPPORTS]->(s:Step)
RETURN v.id AS verse, count(DISTINCT s) AS steps, collect(DISTINCT s.id) AS which ORDER BY steps DESC, verse LIMIT 8;

// Which arguments rest mainly on one root but are filed under a step that does not need the Maker?
MATCH (a:Argument)-[:SUPPORTS]->(s:Step)
WHERE a.root = 'oneness_of_creator' AND NOT (s)-[:DEPENDS_ON*0..]->(:Step {id:'Q10'})
RETURN a.id AS argument, a.name AS name, s.id AS step LIMIT 10;

// Shortest chain from the final step back to the Maker.
MATCH p = shortestPath((:Step {id:'Q40'})-[:DEPENDS_ON*]->(:Step {id:'Q10'}))
RETURN [n IN nodes(p) | n.id + ' ' + n.name] AS chain;

// Which verses stand behind everything a step rests on? (here: the hinge)
MATCH (:Step {id:'Q24'})-[:DEPENDS_ON*0..]->(s:Step)<-[:SUPPORTS]-(:Argument)-[:CITES]->(v:Verse)
RETURN count(DISTINCT v) AS verses, count(DISTINCT s) AS steps;
