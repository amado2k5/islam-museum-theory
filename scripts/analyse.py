#!/usr/bin/env python3
"""How much do the findings depend on single arrows? Removes each needed step from each route in turn.

    python3 scripts/analyse.py
"""
import copy

from check import GOAL, HINGE, MAKER, READINGS, derive, falls_with, load, routes_in

nodes, _ = load()
total = len(nodes) - 1

print("Needed for the hinge in every reading:",
      ", ".join(i for i in nodes if all(HINGE in falls_with(nodes, r, i) for r in READINGS)))
print("Needed for the final step in every reading:",
      ", ".join(i for i in nodes if all(GOAL in falls_with(nodes, r, i) for r in READINGS)))

maker = falls_with(nodes, "argument", MAKER)
text = falls_with(nodes, "argument", "Q23")
print(f"\nReject the Maker: {len(maker)} of {total} fall. Reject the evidence for the text: {len(text)} fall.",
      f"Both hold up {len(maker & text)}. Only the Maker: {len(maker - text)}. Only the text: {len(text - maker)}.")
print("Does the evidence for the text need the Maker?", "yes" if "Q23" in maker else "no")
print("Does the Maker need the evidence for the text?", "yes" if MAKER in text else "no")

print("\nSensitivity: with any one arrow removed, how many steps fall with each of these (lowest to highest):")
for reading in READINGS:
    seen = {i: [] for i in (MAKER, "Q23", HINGE, "Q05")}
    trials = 0
    for i in nodes:
        for k, route in enumerate(nodes[i]["routes"]):
            if reading not in route.get("readings", READINGS) or len(route["needs"]) < 2:
                continue
            for dep in route["needs"]:
                changed = copy.deepcopy(nodes)
                changed[i]["routes"][k]["needs"].remove(dep)
                trials += 1
                for s in seen:
                    seen[s].append(len(falls_with(changed, reading, s)))
    print(f"  {READINGS[reading]} ({trials} trials):",
          "; ".join(f"{s} {min(v)} to {max(v)}, as drawn {len(falls_with(nodes, reading, s))}" for s, v in seen.items()))
