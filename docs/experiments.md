# Experiments

```bash
python3 -m venv .venv && ./.venv/bin/pip install -r requirements.txt
./.venv/bin/python scripts/analyse.py   # graph questions, with NetworkX
./.venv/bin/python scripts/logic.py     # four key steps, with the Z3 solver
```

Run on 20 December 2026 against 57 nodes.

## Graph

- 17 of 106 arrows are already implied by a longer path. They are harmless but clutter the picture.
- The final step needs 28 of the other 56 nodes, and six of the seven starting points (all but the inborn turn to God).
- Read as "every support is required", rejecting *people can perceive and understand* topples 48 nodes, *nothing
  makes itself* 44, *there is a Maker* 42.
- Read as "any one support is enough", no single node is unavoidable. The truth lies between the two readings, and
  the model cannot yet say which supports are alternatives. **This is its most important structural flaw.**

## Logic

Four steps were rewritten as propositions. This tests the form of the wording chosen here, never whether a premise is true.

| Step | Follows? | What the solver showed |
|---|---|---|
| A Maker (52:35) | yes | Needs all four premises, including "nothing comes from nothing" and "nothing makes itself". |
| One Maker (21:22) | yes | Needs "two gods would conflict", which is exactly the premise an objector would deny. |
| A reckoning (23:115, 45:21) | yes | No single premise is needed: there are **two separate arguments**, one from justice and one from purpose. The model wrongly draws Q20 as requiring both. |
| From God, so a messenger (2:23) | yes | Needs all four. "If not his own work, it is from God" rules out every other explanation in one line, and is the weakest joint. |
