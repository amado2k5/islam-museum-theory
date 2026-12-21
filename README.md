<p align="center"><img src="web/logo-tile.svg" width="120" alt=""></p>

# The Theory of Islam

Islam set out as 81 connected steps, from what rests on nothing to what rests on everything before it. A project of
[islam.museum](https://islam.museum). The site is [theory.islam.museum](https://theory.islam.museum).

**What it found:** in the order of coming to know, Islam does not hang from one first idea. It stands on two trunks, one about the Maker and one about a man
and a text, which meet at one hinge.

**Made by AI models. No scholar has reviewed it.** It describes what rests on what. It does not decide whether the religion is true, and it gives no
religious rulings. Ordering the creed by dependence is an old idea; [what came before](docs/prior-work.md) says whose.

## Read

- [The theory as a whole](docs/theory.md): start here
- [The 81 chapters](docs/steps/), and [every step with its routes](docs/layers.md)
- The white paper, [in English](paper/theory-of-islam.en.md) and [in Arabic](paper/theory-of-islam.ar.md)
- [The whole book in Arabic](docs/ar/)
- [Hard questions](docs/challenges.md) and [where it can be attacked](docs/gaps.md)
- [Method, and what was and was not checked](docs/method.md), [experiments](docs/experiments.md), [data](docs/data.md),
  [an independent attempt](docs/independent-check.md), [the graph database](docs/neo4j.md)

## Work on it

`data/` holds the steps, the routes and the 443 arguments behind them, and is the source of truth. `docs/` holds the text, `web/` the site's own files.

```bash
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
.venv/bin/python scripts/check.py            # structure, circles, what falls; refreshes the figures
.venv/bin/python scripts/build_book.py
.venv/bin/python scripts/build_site.py       # writes dist/
```

A language is `docs/<lang>/`, `data/<lang>/` and `data/words/<lang>.yaml`, written by `data/words/GUIDE.md` and its own `GUIDE.md`; it is published once it stands in `LANGS` in
`scripts/words.py`. A translation paraphrases scripture and never types it: `scripts/check_quotes.py` finds the runs that slipped in.

Every push is checked and built. **Only the founder deploys**, by starting *Deploy to theory.islam.museum* in the Actions tab. It publishes the site,
checks the live address, and tells search engines through IndexNow which pages changed.

Corrections are very welcome, above all from scholars: please open an issue and name the step (for example Q38).

## Licence

Text CC BY-SA 4.0, data CC0 1.0, code MIT. See [LICENSE.md](LICENSE.md). Fonts: Source Serif 4 and Inter, SIL Open Font License 1.1.
