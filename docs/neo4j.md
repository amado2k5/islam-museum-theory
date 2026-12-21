# The graph database

The theory is also kept in Neo4j, so that anyone working on it can ask questions of it as a graph. The files in `data/` remain the source
of truth; the database is rebuilt from them. It has no connection to islam.museum's own databases.

```bash
# online (Neo4j AuraDB): put NEO4J_URI, NEO4J_USERNAME and NEO4J_PASSWORD in the untracked file .env.aura
./.venv/bin/python scripts/load_neo4j.py --env .env.aura

# or on GitHub: the workflow "Load the theory into Neo4j", with the same values as repository secrets

# or on this computer
scripts/neo4j.sh setup
scripts/neo4j.sh start
./.venv/bin/python scripts/load_neo4j.py
scripts/neo4j.sh stop
```

Sample questions: `db/queries.cypher`.

## What is in it (20 December 2026)

81 steps in 10 parts, 141 routes, 443 arguments, and the verses and hadith they cite. A step `HAS_ROUTE` to each of its routes, and a
route `NEEDS` steps. Each route lists the readings in which it is open.
