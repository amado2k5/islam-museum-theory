# A theory of Islam

A research project of [islam.museum](https://islam.museum): can Islam be set out as connected steps, from the one that
depends on nothing to the one that depends on everything before it?

**Second draft. Made by AI models, not reviewed by a scholar, not published.**

The finding so far: not one root but two trunks, the Maker and the evidence for the text, which meet at one hinge.

- [The theory](docs/theory.md): start here
- [All steps, level by level](docs/layers.md)
- [Where it can be attacked](docs/gaps.md)
- [Has this been done before?](docs/prior-work.md)
- [Method, and what is not done](docs/method.md)
- [Data on hand and missing](docs/data.md)
- [Graph and logic experiments](docs/experiments.md)
- [The local graph database](docs/neo4j.md)
- `site/index.html`: the graph, to open in a browser

```bash
python3 scripts/check.py --museum ../islam-museum
```

`data/quran/`, `data/hadith/` and `data/others/` hold the nodes. `data/quran-arguments/` (338) and
`data/hadith-arguments/` (65) hold what is behind them.
