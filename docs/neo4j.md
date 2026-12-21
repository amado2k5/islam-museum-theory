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

## First findings (20 December 2026)

- Loaded: 57 steps, 106 dependencies, 392 arguments, 2,322 verses, 90 hadith references.
- **Seven Qur'an and hadith steps have no extracted argument behind them**: how a report is accepted, love of God and
  the Messenger, knowledge, community and authority (all added after the hadith sweep, with report numbers only), and
  acts of worship, open forgiveness and divine measure. They are asserted, not yet demonstrated from the sources.
- The hinge (the text is from God) rests, with everything under it, on 15 steps whose arguments cite 1,168 verses.
