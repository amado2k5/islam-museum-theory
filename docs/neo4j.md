# The local graph database

A Neo4j used only by this research: it listens on this computer alone (ports 7475 and 7688), keeps its data on the
microSD (`islam-museum-theory-neo4j/`), needs no account, and has no connection to islam.museum's production or UAT
databases. The files in `data/` remain the source of truth; the database is rebuilt from them.

```bash
brew install neo4j
scripts/neo4j.sh setup
scripts/neo4j.sh start
./.venv/bin/python scripts/load_neo4j.py
scripts/neo4j.sh stop
```

Browse at http://127.0.0.1:7475 (user `neo4j`, password in the untracked `.env`). Sample questions: `db/queries.cypher`.

## What is in it (20 December 2026)

59 steps, 71 routes, 403 arguments, 2,328 verses, 100 hadith references. A step `HAS_ROUTE` to each of its routes, and a
route `NEEDS` steps. The first load showed seven steps with no argument behind them; the arrow review filled all seven.
