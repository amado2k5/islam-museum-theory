# Experiments

```bash
python3 scripts/analyse.py              # what every reading needs, and how much rests on single arrows
./.venv/bin/python scripts/logic.py     # do key steps follow from their premises? (Z3 solver)
```

Run on 20 December 2026 on 59 steps and 403 arguments.

## Structure

- Reject the Maker: 43 of 58 steps fall. Reject the evidence for the text: 29 fall, all of which also need the Maker.
- Neither trunk needs the other.
- **Sensitivity.** Removing any one needed step from any route (80 to 91 trials per reading) moves these counts from as
  drawn down to 0, never up. So "which step is largest" is fairly stable, but each hub hangs by one critical arrow.

## Logic

This tests the form of the wording chosen, never whether a premise is true. Every premise below turned out to be needed.

| Step | Premise an objector would press |
|---|---|
| A Maker (52:35) | nothing comes from nothing |
| One Maker (21:22) | two gods would conflict |
| A reckoning, from justice (45:21) | the Maker is just |
| A reckoning, from purpose (23:115) | nothing the Maker does is aimless |
| The hinge (2:23, 4:82) | if not his own work, it is from the Maker and no other source; the Maker does not deceive |

The first draft treated the two arguments for a reckoning as one step needing both. They are independent, and that
finding led to routes being added to the whole model.
