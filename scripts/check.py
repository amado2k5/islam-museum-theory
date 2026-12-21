#!/usr/bin/env python3
"""Check the theory graph and regenerate docs/layers.md and site/graph.js.

    python3 scripts/check.py                            # structure
    python3 scripts/check.py --museum ../islam-museum   # also every verse and hadith reference

A step has one or more ROUTES. A route lists the earlier steps an argument uses together; any one route is counted as enough.
Premises a chapter states but the drawing leaves out are not counted.
A route without `readings` holds in every reading; a route may be limited to some of them:

    argument  the order drawn from the Qur'an's own arguments
    ashari    after al-Juwayni, al-Ghazali, al-Razi and al-Iji
    maturidi  after al-Maturidi, Abu al-Mu'in al-Nasafi and Ibn al-Humam
    mutazili  after the Sharh al-Usul al-Khamsa and al-Zamakhshari; the Imami works read follow nearly the same order
    athari    after Ibn Taymiyya and Ibn Abi al-Izz
    today     the first reading, for someone who meets the messenger only through transmission

A route marked `partial` is one its chapter says does not go the whole way alone; it is still counted.
`not_held_in` names readings that reject a step.
`helped_by` names steps that make a step more plausible without being needed; it is not counted.

Needs PyYAML.
"""
import argparse
import json
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
LAYERS = ["quran", "hadith", "others"]
READINGS = {
    "argument": "From the Qur'an's arguments",
    "ashari": "Ash'ari",
    "maturidi": "Maturidi",
    "mutazili": "Mu'tazili",
    "athari": "Athari",
    "today": "A reader today",
}
KINDS = {"condition", "starting-point", "premise", "conclusion", "report", "practice", "goal"}
WARRANTS = {"reason", "experience", "history", "revelation"}
MAKER, CLAIM, HINGE, TRUE, GOAL = "Q10", "Q08", "Q24", "Q43", "Q40"


def load():
    nodes, errors = {}, []
    for layer in LAYERS:
        for path in sorted((ROOT / "data" / layer).glob("*.yaml")):
            for node in yaml.safe_load(path.read_text()) or []:
                if node["id"] in nodes:
                    errors.append(f"duplicate id {node['id']}")
                node["layer"] = layer
                nodes[node["id"]] = node
    return nodes, errors


def load_arguments():
    return [a for p in sorted((ROOT / "data").glob("*-arguments/*.yaml")) for a in yaml.safe_load(p.read_text()) or []]


def check_nodes(nodes):
    errors = []
    for nid, n in nodes.items():
        for field in ("name", "statement", "kind", "warrant"):
            if not n.get(field):
                errors.append(f"{nid}: missing {field}")
        if n.get("kind") not in KINDS:
            errors.append(f"{nid}: unknown kind {n.get('kind')}")
        if n.get("warrant") not in WARRANTS:
            errors.append(f"{nid}: unknown warrant {n.get('warrant')}")
        if "routes" not in n:
            errors.append(f"{nid}: no routes field (use an empty list for a starting point)")
        errors += [f"{nid}: helped by unknown step {d}" for d in n.get("helped_by", []) if d not in nodes]
        for r in n.get("routes", []):
            allowed = LAYERS.index(r.get("layer", n["layer"]))
            if not r.get("needs") or not r.get("by"):
                errors.append(f"{nid}: a route needs both `by` and `needs`")
            for reading in r.get("readings", []):
                if reading not in READINGS:
                    errors.append(f"{nid}: unknown reading {reading}")
            for dep in r.get("needs", []):
                if dep not in nodes:
                    errors.append(f"{nid}: needs unknown step {dep}")
                elif LAYERS.index(nodes[dep]["layer"]) > allowed:
                    errors.append(f"{nid}: route '{r['by']}' uses the later-layer step {dep} without saying so")
    return errors


def routes_in(node, reading):
    return [r["needs"] for r in node["routes"] if reading in r.get("readings", READINGS)]


def derive(nodes, reading, without=()):
    """Steps that can be reached, each with its level (its shallowest complete route), rejecting `without`."""
    level = {i: 0 for i, n in nodes.items() if not n["routes"] and i not in without}
    changed = True
    while changed:
        changed = False
        for i, n in nodes.items():
            if i in without or not n["routes"]:
                continue
            ready = [1 + max(level[d] for d in needs) for needs in routes_in(n, reading) if all(d in level for d in needs)]
            if ready and min(ready) < level.get(i, len(nodes) + 1):
                level[i] = min(ready)
                changed = True
    return level


def find_cycle(nodes, reading):
    done = set()

    def visit(i, trail):
        if i in done:
            return None
        if i in trail:
            return trail[trail.index(i):] + [i]
        for needs in routes_in(nodes[i], reading):
            for d in needs:
                found = visit(d, trail + [i])
                if found:
                    return found
        done.add(i)
        return None

    return next((c for c in (visit(i, []) for i in nodes) if c), None)


def falls_with(nodes, reading, rejected):
    """Steps lost, besides the rejected one, when one step is rejected."""
    return set(derive(nodes, reading)) - set(derive(nodes, reading, {rejected})) - {rejected}


def check_refs(nodes, arguments, museum):
    errors, passages = [], museum / "data" / "passage"
    if not passages.is_dir():
        return [f"no passage records under {museum}"]

    def verse(owner, ref):
        if not re.fullmatch(r"\d+:\d+", str(ref)) or not (passages / f"quran-{ref.replace(':', '-')}.yaml").exists():
            errors.append(f"{owner}: no such verse {ref}")

    for nid, n in nodes.items():
        for ref in n.get("verses", []):
            verse(nid, ref)
        for h in n.get("hadith", []):
            book, _, num = h.partition(" ")
            if not (passages / f"{book}-{num.zfill(4 + (not num.isdigit()))}.yaml").exists():
                errors.append(f"{nid}: hadith {h} has no passage record in the museum")
    for a in arguments:
        for ref in a.get("verses") or []:
            verse(a["id"], ref)
    return errors


def report(nodes, arguments):
    levels = {r: derive(nodes, r) for r in READINGS}
    lost = {r: {i: falls_with(nodes, r, i) for i in nodes} for r in READINGS}
    behind = {i: sum(a["node"] == i for a in arguments) for i in nodes}
    out = ["# The steps, from no dependency to most dependency", "",
           "Generated by `scripts/check.py`. Do not edit by hand.", "",
           f"{len(nodes)} steps with {len(arguments)} arguments behind them. A step may have several routes; one complete",
           "route is enough. Levels below follow the Qur'an's own arguments.", "",
           "## Does everything hang from one step?", "",
           "How many of the other steps are lost if one step is rejected, in each reading:", "",
           "| Step | " + " | ".join(READINGS.values()) + " |", "|---|" + "---|" * len(READINGS)]
    for i in sorted(nodes, key=lambda i: -max(len(lost[r][i]) for r in READINGS))[:18]:
        out.append(f"| {i} {nodes[i]['name']} | " + " | ".join(str(len(lost[r][i])) for r in READINGS) + " |")
    for target in (MAKER, HINGE, TRUE, GOAL):
        out += ["", f"## What cannot be missing for {target} ({nodes[target]['name']})", ""]
        for r, label in READINGS.items():
            need = [i for i in nodes if target in lost[r][i]]
            out.append(f"- **{label}** ({len(need)}): " + (", ".join(need) or "nothing: more than one route") + ".")
    main_levels = levels["argument"]
    for lv in range(max(main_levels.values()) + 1):
        out += ["", f"## Level {lv}", ""]
        for i, n in nodes.items():
            if main_levels[i] != lv:
                continue
            count = "" if n["layer"] == "others" else f", {behind[i]} arguments"
            out.append(f"- **{i} {n['name']}** ({n['layer']}, {n['kind']}, known by {n['warrant']}{count}). {n['statement']}")
            for r in n["routes"]:
                only = f" _({'; '.join(READINGS[x] for x in r['readings'])})_" if r.get("readings") else ""
                partial = f" _(partial: {r['partial']})_" if r.get("partial") else ""
                out.append(f"  - {r['by']}: {', '.join(r['needs'])}{only}{partial}")
            if n.get("helped_by"):
                out.append(f"  - made more plausible by, but not needing: {', '.join(n['helped_by'])}")
            if n.get("note"):
                out.append(f"  - Note: {n['note']}")
    (ROOT / "docs" / "layers.md").write_text("\n".join(out) + "\n")
    graph = [dict(n, arguments=behind[i], levels={r: levels[r].get(i) for r in READINGS}) for i, n in nodes.items()]
    (ROOT / "site" / "graph.js").write_text(
        "window.READINGS = " + json.dumps(READINGS) + ";\nwindow.GRAPH = " + json.dumps(graph, ensure_ascii=False) + ";\n")


# How single authors reach "the Maker does not deceive" (Q09.md gives the citations): reading, the routes each accepts, and
# whether the author uses the proof from possibility (O04).
AUTHORS = {
    "al-Ghazali": ("ashari", ["what is in the mind of one who knows cannot be false"], False),
    "al-Sanusi": ("ashari", ["what is in the mind of one who knows cannot be false"], False),
    "al-Razi": ("ashari", ["deceit is a deficiency, and God has none"], True),
    "al-Maturidi": ("maturidi", ["deceit is wrong, and one who knows this and needs nothing does not do it"], True),
    "Ibn al-Humam": ("maturidi", ["deceit is a deficiency, and God has none"], True),
    "the *Sharh al-Usul al-Khamsa*": ("mutazili", ["deceit is wrong, and one who knows this and needs nothing does not do it"], True),
    "Ibn Taymiyya": ("athari", ["deceit is a deficiency, and God has none", "from wisdom"], True),
}


def author_table(nodes):
    rows = ["| Author | Moral knowledge (Q05) | Wrong is wrong for any agent (Q49) | God needs nothing (Q42) | God has no defect (Q46) | Dependence ends (Q45) |",
            "|---|---|---|---|---|---|"]
    for author, (reading, kept, possibility) in AUTHORS.items():
        own = dict(nodes, Q09=dict(nodes["Q09"], routes=[r for r in nodes["Q09"]["routes"] if r["by"] in kept]))
        assert len(own["Q09"]["routes"]) == len(kept), author
        if not possibility:
            own = {i: dict(n, routes=[r for r in n["routes"] if "O04" not in r["needs"]]) if n["routes"] else n
                   for i, n in own.items()}
        rows.append(f"| {author} | " + " | ".join(
            "denied" if reading in nodes[s].get("not_held_in", []) else str(len(falls_with(own, reading, s)))
            for s in ("Q05", "Q49", "Q42", "Q46", "Q45")) + " |")
    return "\n".join(rows)


def fill_statement(nodes):
    """Write the computed figures into the table in docs/theory.md."""
    path = ROOT / "docs" / "theory.md"

    def row(m):
        return f"| {m[1]}({m[2]}) | " + " | ".join(str(len(falls_with(nodes, r, m[2]))) for r in READINGS) + " |"

    if path.exists():
        path.write_text(re.sub(r"^\| ([^|]*)\((\w\d\d)\) \|[\d| ]+\|$", row, path.read_text(), flags=re.M))
        path.write_text(re.sub(r"(?s)(<!-- authors -->\n).*?(<!-- /authors -->)",
                               lambda m: m[1] + author_table(nodes) + "\n" + m[2], path.read_text()))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--museum", type=pathlib.Path)
    args = ap.parse_args()
    nodes, errors = load()
    arguments = load_arguments()
    errors += check_nodes(nodes)
    ids = [a["id"] for a in arguments]
    errors += [f"duplicate argument id {i}" for i in sorted({i for i in ids if ids.count(i) > 1})]
    errors += [f"{a['id']}: filed under unknown step {a.get('node')}" for a in arguments if a.get("node") not in nodes]
    if not errors:
        for r in READINGS:
            cycle = find_cycle(nodes, r)
            if cycle:
                errors.append(f"{r}: circle " + " -> ".join(cycle))
            else:
                errors += [f"{r}: {i} cannot be reached" for i in set(nodes) - set(derive(nodes, r))
                           if r not in nodes[i].get("not_held_in", [])]
    if args.museum and not errors:
        errors += check_refs(nodes, arguments, args.museum)
    if errors:
        print("\n".join(errors))
        print(f"{len(errors)} errors")
        return 1
    report(nodes, arguments)
    fill_statement(nodes)
    filed = {a["node"] for a in arguments}
    bare = [i for i, n in nodes.items() if n["layer"] != "others" and i not in filed]
    print(f"ok: {len(nodes)} steps, {len(arguments)} arguments, no circle in any of {len(READINGS)} readings;",
          "steps with nothing behind them:", ", ".join(bare) or "none")
    return 0


if __name__ == "__main__":
    sys.exit(main())
