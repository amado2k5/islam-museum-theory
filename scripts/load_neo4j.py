#!/usr/bin/env python3
"""Load the theory into its own Neo4j, replacing what is there: the local one, or an online one named in an env file
or in the environment (NEO4J_URI, NEO4J_USERNAME, NEO4J_PASSWORD, NEO4J_DATABASE), as the workflow does.

    ./.venv/bin/python scripts/load_neo4j.py [--env .env.aura]
"""
import argparse
import os
import pathlib

import yaml
from neo4j import GraphDatabase

from check import READINGS

ROOT = pathlib.Path(__file__).resolve().parent.parent
OURS = {"Step", "Route", "Argument", "Verse", "Hadith", "Part"}
ap = argparse.ArgumentParser()
ap.add_argument("--env", type=pathlib.Path, help="file with NEO4J_URI, NEO4J_USERNAME and NEO4J_PASSWORD")
args_ = ap.parse_args()
DATABASE = None
if args_.env or os.environ.get("NEO4J_URI"):
    env = dict(line.split("=", 1) for line in args_.env.read_text().splitlines() if "=" in line and not line.startswith("#")) if args_.env else os.environ
    env = {k: v.strip().strip('"') for k, v in env.items() if k.startswith("NEO4J_")}
    URI, USER, PASSWORD, DATABASE = env["NEO4J_URI"], env.get("NEO4J_USERNAME") or "neo4j", env["NEO4J_PASSWORD"], env.get("NEO4J_DATABASE") or None
else:
    URI, USER, PASSWORD = "bolt://127.0.0.1:7688", "neo4j", (ROOT / ".env").read_text().strip().split("=", 1)[1]


def read(pattern, layer_from_folder=False):
    for path in sorted((ROOT / "data").glob(pattern)):
        for row in yaml.safe_load(path.read_text()) or []:
            if layer_from_folder:
                row["layer"] = path.parent.name
            yield row


steps = list(read("quran/*.yaml", True)) + list(read("hadith/*.yaml", True)) + list(read("others/*.yaml", True))
args = list(read("*-arguments/*.yaml"))
step_rows = [{k: s.get(k) for k in ("id", "name", "statement", "kind", "warrant", "layer", "note", "not_held_in")} for s in steps]
routes = [{"step": s["id"], "id": f"{s['id']}-{k + 1}", "by": r["by"], "readings": r.get("readings", list(READINGS)), "partial": r.get("partial"), "needs": r["needs"]}
          for s in steps for k, r in enumerate(s["routes"])]
helped = [{"a": s["id"], "b": d} for s in steps for d in s.get("helped_by", [])]
verses = [{"step": s["id"], "ref": str(v)} for s in steps for v in s.get("verses", [])]
arg_rows = [{"id": a["id"], "node": a["node"], "name": a["name"], "claim": a["claim"], "root": a.get("root"),
             "premises": a.get("premises", []), "verses": [str(v) for v in a.get("verses") or []],
             "hadith": (a.get("museum_refs") or []) + [f"{r} (data file)" for r in a.get("data_file_refs") or []]} for a in args]

with GraphDatabase.driver(URI, auth=(USER, PASSWORD)) as driver:
    def run(query, **kw):
        return driver.execute_query(query, database_=DATABASE, **kw).records

    strange = {l for r in run("MATCH (n) UNWIND labels(n) AS l RETURN DISTINCT l") for l in r.values()} - OURS
    if strange:
        raise SystemExit(f"this database holds something else ({sorted(strange)}): nothing was changed")
    run("MATCH (n) DETACH DELETE n")
    for label in sorted(OURS):
        run(f"CREATE CONSTRAINT {label.lower()}_id IF NOT EXISTS FOR (n:{label}) REQUIRE n.id IS UNIQUE")
    run("UNWIND $rows AS r CREATE (s:Step) SET s = r", rows=step_rows)
    run("""UNWIND $rows AS r MATCH (s:Step {id:r.step})
           CREATE (s)-[:HAS_ROUTE]->(t:Route {id:r.id, by:r.by, readings:r.readings, partial:r.partial})
           WITH r, t UNWIND r.needs AS d MATCH (n:Step {id:d}) CREATE (t)-[:NEEDS]->(n)""", rows=routes)
    parts = [{"id": f"P{k:02}", "order": k, "title": p["title"], "about": p["about"], "steps": p["steps"]}
             for k, p in enumerate(yaml.safe_load((ROOT / "data" / "parts.yaml").read_text()), 1)]
    run("""UNWIND $rows AS r CREATE (p:Part {id:r.id, order:r.order, title:r.title, about:r.about})
           WITH r, p UNWIND range(0, size(r.steps) - 1) AS i MATCH (s:Step {id:r.steps[i]}) CREATE (p)-[:HAS_STEP {order:i + 1}]->(s)""", rows=parts)
    run("UNWIND $rows AS r MATCH (a:Step {id:r.a}), (b:Step {id:r.b}) CREATE (a)-[:HELPED_BY]->(b)", rows=helped)
    run("UNWIND $rows AS r MATCH (s:Step {id:r.step}) MERGE (v:Verse {id:r.ref}) CREATE (s)-[:CITES]->(v)", rows=verses)
    run("""UNWIND $rows AS r MATCH (s:Step {id:r.node})
           CREATE (a:Argument {id:r.id, name:r.name, claim:r.claim, root:r.root, premises:r.premises})-[:SUPPORTS]->(s)
           FOREACH (v IN r.verses | MERGE (x:Verse {id:v}) CREATE (a)-[:CITES]->(x))
           FOREACH (h IN r.hadith | MERGE (y:Hadith {id:h}) CREATE (a)-[:CITES]->(y))""", rows=arg_rows)
    for r in run("MATCH (n) RETURN labels(n)[0] AS label, count(*) AS n ORDER BY label"):
        print(r["label"], r["n"])
    print("NEEDS", run("MATCH ()-[r:NEEDS]->() RETURN count(r) AS n")[0]["n"], "expected", sum(len(r["needs"]) for r in routes))
