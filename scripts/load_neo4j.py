#!/usr/bin/env python3
"""Load the theory into the local Neo4j, replacing what is there.

    ./.venv/bin/python scripts/load_neo4j.py
"""
import pathlib

import yaml
from neo4j import GraphDatabase

ROOT = pathlib.Path(__file__).resolve().parent.parent
PASSWORD = (ROOT / ".env").read_text().strip().split("=", 1)[1]


def read(pattern, layer_from_folder=False):
    for path in sorted((ROOT / "data").glob(pattern)):
        for row in yaml.safe_load(path.read_text()) or []:
            if layer_from_folder:
                row["layer"] = path.parent.name
            yield row


steps = list(read("quran/*.yaml", True)) + list(read("hadith/*.yaml", True)) + list(read("others/*.yaml", True))
args = list(read("*-arguments/*.yaml"))
step_rows = [{k: s.get(k) for k in ("id", "name", "statement", "kind", "warrant", "layer", "note")} for s in steps]
needs = [{"a": s["id"], "b": d} for s in steps for d in s.get("depends_on", [])]
verses = [{"step": s["id"], "ref": str(v)} for s in steps for v in s.get("verses", [])]
arg_rows = [{"id": a["id"], "node": a["node"], "name": a["name"], "claim": a["claim"], "root": a.get("root"),
             "premises": a.get("premises", []), "verses": [str(v) for v in a.get("verses") or []],
             "hadith": a.get("museum_refs") or []} for a in args]

with GraphDatabase.driver("bolt://127.0.0.1:7688", auth=("neo4j", PASSWORD)) as driver:
    def run(query, **kw):
        return driver.execute_query(query, **kw).records

    run("MATCH (n) DETACH DELETE n")
    for label in ("Step", "Argument", "Verse", "Hadith"):
        run(f"CREATE CONSTRAINT {label.lower()}_id IF NOT EXISTS FOR (n:{label}) REQUIRE n.id IS UNIQUE")
    run("UNWIND $rows AS r CREATE (s:Step) SET s = r", rows=step_rows)
    run("UNWIND $rows AS r MATCH (a:Step {id:r.a}), (b:Step {id:r.b}) CREATE (a)-[:DEPENDS_ON]->(b)", rows=needs)
    run("UNWIND $rows AS r MATCH (s:Step {id:r.step}) MERGE (v:Verse {id:r.ref}) CREATE (s)-[:CITES]->(v)", rows=verses)
    run("""UNWIND $rows AS r MATCH (s:Step {id:r.node})
           CREATE (a:Argument {id:r.id, name:r.name, claim:r.claim, root:r.root, premises:r.premises})-[:SUPPORTS]->(s)
           FOREACH (v IN r.verses | MERGE (x:Verse {id:v}) CREATE (a)-[:CITES]->(x))
           FOREACH (h IN r.hadith | MERGE (y:Hadith {id:h}) CREATE (a)-[:CITES]->(y))""", rows=arg_rows)
    for r in run("MATCH (n) RETURN labels(n)[0] AS label, count(*) AS n ORDER BY label"):
        print(r["label"], r["n"])
    print("DEPENDS_ON", run("MATCH ()-[r:DEPENDS_ON]->() RETURN count(r) AS n")[0]["n"], "expected", len(needs))
