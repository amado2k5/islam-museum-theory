# Method

1. **Argument mapping.** Record every claim that comes with a reason, its premises (stated or silently assumed), and
   where it is found.
2. **Steps and routes.** Group arguments with the same conclusion into one step. Give each step its routes: what a
   route lists is needed together; one route is enough.
3. **Readings.** A route can belong to some readings only, so a dispute between schools is drawn, not settled.
4. **No circles.** What the proof of the text rests on may not itself be proved from the text. `scripts/check.py`
   enforces this in every reading.
5. **Layers.** Qur'an, then hadith, then later works. A route that reaches into a later layer must say so.

Scripture is never typed or generated here. Verses are cited by number and checked against the frozen text in the
islam.museum repository.

## The arrow review of 20 December 2026

Every arrow was reconsidered against two reports made for the purpose, on [commentaries](../data/checks/tafsir-check.md)
and [creed works](../data/checks/creed-orders.md). Main changes:

- alternative routes and four readings replace a single list of dependencies;
- the evidence for the text no longer depends on the Maker or on moral knowledge;
- a hidden premise is now a step: the Maker does not deceive;
- a missing observation is now a step: accounts are not settled in this life;
- the Last Day can be argued as well as reported;
- acts of worship rest on worship being owed and on revelation, not on their wisdom being seen;
- 17 arguments refiled and 11 added, so that no Qur'an or hadith step stands without one.

## Checked, and not checked

| Checked | Not checked |
|---|---|
| Every cited verse exists | Whether each of the 333 arguments is rightly read from its verses |
| No circle in any reading | Whether a scholar would draw these arrows |
| Every step can be reached in every reading | The readings of schools beyond the few works named |
| Agreement with a blind second tagging on 80 arguments | Agreement with a human, or with a different family of model |
| Key verses against commentaries | The rest of the verses |

## Not done

- Reading Gwynne, al-Alma'i and al-Ghazali's *Qistas* in full (see [prior-work.md](prior-work.md)), and page citations.
- A Maturidi, a Mu'tazili and a Shia reading, each from its own works.
- Most of the hadith corpus, beyond searching.
- Scholar review. Arabic and the museum's other languages.
- Publishing. Nothing is deployed; the founder starts every deploy.
