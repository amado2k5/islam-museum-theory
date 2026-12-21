# Experiments

```bash
python3 scripts/check.py --museum ../islam-museum     # structure, circles, verses; writes layers.md and the figures
python3 scripts/check_text.py --museum ../islam-museum --hadith <folder of hadith data>   # every citation in the chapters
python3 scripts/analyse.py                            # what every reading needs; how much rests on single arrows
./.venv/bin/python scripts/logic.py                   # do key steps follow from their premises? (Z3 solver)
```

## Structure (70 steps, 408 arguments, six readings)

- **No circle** in any reading, and every step can be reached in every reading.
- **Needed for the hinge in every reading:** perception, warrant, an ordered world, that he recited the text and made the
  claim, a Maker, one who knows and can do all, who has will and can address people, and that no other hidden agent produced
  the text.
- **The two trunks are independent.** Rejecting the Maker does not touch the fact that he recited the text and made the claim,
  and the reverse. Rejecting the first brings down 47 of the other 69 steps, the second 33; 30 need both.
- **Sensitivity.** Each needed step was removed from each route in turn (162 to 177 trials in each reading). The Maker still
  carries at least 41 steps in four of the six readings. In the Ash'ari reading and for a reader today, one removal cuts
  its weight sharply, because other proofs then stand in for it.

## Logic

Seven key inferences were written as propositions and tested. All are valid, and in each every premise is needed. That says
nothing about whether the premises are true. It shows which ones an objector has to deny.

| Inference | The premise under most pressure |
|---|---|
| A Maker (52:35) | nothing comes from nothing |
| One Maker (21:22) | two gods would conflict |
| A reckoning, from justice (45:21) | a just Maker who leaves accounts unsettled must settle them later |
| A reckoning, from purpose (23:115) | without a return, creation would be aimless |
| The hinge, by the sign (2:23, 17:88) | it is no other hidden agent's |
| From sent to true (4:87) | he passed the message on as he received it |
| Does not deceive | deceit is a deficiency, and one who lacks nothing has none |
