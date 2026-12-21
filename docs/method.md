# Method

1. **Argument mapping.** For each source, record every claim that comes with a reason, its premises (stated, or assumed
   silently), and where it is found.
2. **Nodes.** Group arguments that reach the same conclusion into one node, and list what that conclusion needs.
3. **Graph checks.** `scripts/check.py` rejects circles, unknown dependencies and references that do not exist in the
   museum's records, computes the levels, and counts how much hangs from each node.
4. **Layers.** Qur'an first. Hadith second, later works third. A node may depend on its own layer or an earlier one,
   never a later one, so it is visible what each layer adds.

Scripture is never typed or generated here. Verses are cited by number and checked against the frozen Tanzil text held
in the islam.museum repository.

## What was checked, and what was not

| Checked | Not checked |
|---|---|
| Every cited verse number exists | Whether every one of the 333 arguments is rightly read from its verses |
| The graph has no circles | Whether each arrow is right |
| Every argument is filed under one node | A second, independent tagging to measure agreement |
| | The readings against Arabic text and classical tafsir (readers worked from one English translation) |

## What is not done

- A full hadith layer: this one is a selection from two collections and the Forty.
- Page citations for the later works; reading Gwynne, al-Alma'i and al-Ghazali in full (see [prior-work.md](prior-work.md)).
- Formal testing beyond the four steps in [experiments.md](experiments.md); marking which supports are alternatives.
- A re-tagging by a different model family, and scholar review.
- Arabic and the museum's other languages.
- Publishing at theory.islam.museum. Nothing is deployed; the founder starts every deploy.

## Tools that could strengthen it

Argdown or the Argument Interchange Format for the maps; NetworkX for graph analysis; Lean or Z3 for validity; the
Quranic Arabic Corpus for the Arabic.
