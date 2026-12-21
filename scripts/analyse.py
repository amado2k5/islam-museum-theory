#!/usr/bin/env python3
"""Graph experiments: does every conclusion have to pass through one node?

    ./.venv/bin/python scripts/analyse.py
"""
import json
import pathlib

import networkx as nx

ROOT = pathlib.Path(__file__).resolve().parent.parent
nodes = {n["id"]: n for n in json.loads((ROOT / "site" / "graph.js").read_text()[len("window.GRAPH = "):-2])}

g = nx.DiGraph((d, i) for i, n in nodes.items() for d in n["depends_on"])
g.add_nodes_from(nodes)
starts = [i for i in g if g.in_degree(i) == 0]

print("Redundant arrows (already implied by a longer path):",
      g.number_of_edges() - nx.transitive_reduction(g).number_of_edges(), "of", g.number_of_edges())

# A step needs ALL it depends on, so X is unavoidable for Y exactly when X is an ancestor of Y.
goal = "Q40"
needed = nx.ancestors(g, goal)
print(f"The final step {goal} needs {len(needed)} of {len(nodes) - 1} other nodes;",
      "starting points among them:", sorted(needed & set(starts)))

print("\nIf one node is rejected, how much falls with it:")
for i in sorted(nodes, key=lambda i: -len(nx.descendants(g, i)))[:10]:
    print(f"  {i:4} {len(nx.descendants(g, i)):3}  {nodes[i]['name']}")

# The other reading: a step survives if ANY one route to it survives. Dominators answer that.
h = g.copy()
h.add_edges_from(("ROOT", s) for s in starts)
idom = nx.immediate_dominators(h, "ROOT")


def chain(i):
    out = []
    while idom.get(i, "ROOT") != "ROOT":
        i = idom[i]
        out.append(i)
    return out


print(f"\nNodes every route to {goal} passes through (if any one support were enough):",
      chain(goal)[::-1] or "none")
