#!/usr/bin/env python3
"""Logic experiments: do the key steps follow from their premises, and which premises are doing the work?

Each step is written as propositional sentences. "Valid" means no assignment makes all premises true and the
conclusion false. The result is only as good as the wording chosen here; it tests form, never truth.

    ./.venv/bin/python scripts/logic.py
"""
from z3 import And, Bool, Implies, Not, Or, Solver, sat, unsat

made, has_maker, self_made, from_nothing = map(Bool, ("made", "has_maker", "self_made", "from_nothing"))
two, conflict, order = map(Bool, ("two_gods", "they_conflict", "ordered_world"))
aimless, settled, return_ = map(Bool, ("aimless", "accounts_settled_here", "there_is_a_return"))
just = Bool("maker_is_just")
own, revealed, matched, honest, true_ = map(
    Bool, ("his_own_work", "from_the_Maker", "could_be_matched", "maker_does_not_deceive", "message_is_true"))

STEPS = {
    "A Maker (52:35)": (
        {"the world and we are made": made,
         "what is made is from nothing, self-made, or has a maker": Implies(made, Or(from_nothing, self_made, has_maker)),
         "nothing comes from nothing": Not(from_nothing),
         "nothing makes itself": Not(self_made)},
        has_maker),
    "One Maker (21:22)": (
        {"two gods would conflict": Implies(two, conflict),
         "conflict would wreck the order": Implies(conflict, Not(order)),
         "the world is ordered": order},
        Not(two)),
    "A reckoning, from justice (45:21)": (
        {"the Maker is just": just,
         "accounts are not settled in this life": Not(settled),
         "a just Maker leaving accounts unsettled needs a return": Implies(And(just, Not(settled)), return_)},
        return_),
    "A reckoning, from purpose (23:115)": (
        {"nothing the Maker does is aimless": Not(aimless),
         "no return would make creation aimless": Implies(Not(return_), aimless)},
        return_),
    "The hinge (2:23, 4:82)": (
        {"if it were his own work it could be matched": Implies(own, matched),
         "it has not been matched": Not(matched),
         "if not his own work it is from the Maker, and not from any other source": Implies(Not(own), revealed),
         "the Maker does not deceive": honest,
         "what comes from one who does not deceive is true": Implies(And(revealed, honest), true_)},
        true_),
}


def valid(premises, conclusion):
    s = Solver()
    s.add(*premises, Not(conclusion))
    result = s.check()
    assert result in (sat, unsat)
    return result == unsat


for name, (premises, conclusion) in STEPS.items():
    print(f"\n{name}: {'follows' if valid(premises.values(), conclusion) else 'DOES NOT FOLLOW'}")
    for label, p in premises.items():
        rest = [q for k, q in premises.items() if k != label]
        print(f"  {'needed    ' if not valid(rest, conclusion) else 'not needed'}  {label}")
