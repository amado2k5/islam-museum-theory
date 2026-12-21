#!/usr/bin/env python3
"""Logic experiments: do four key steps follow from their premises, and which premises are doing the work?

Each step is written as propositional sentences. "Valid" means no assignment makes all premises true and the
conclusion false. The result is only as good as the wording chosen here; it tests form, never truth.

    ./.venv/bin/python scripts/logic.py
"""
from z3 import And, Bool, Implies, Not, Or, Solver, sat, unsat

made, has_maker, self_made, from_nothing = map(Bool, ("made", "has_maker", "self_made", "from_nothing"))
two, conflict, order = map(Bool, ("two_gods", "they_conflict", "ordered_world"))
aimless, settled, return_ = map(Bool, ("aimless", "accounts_settled_here", "there_is_a_return"))
just = Bool("maker_is_just")
own, revealed, messenger, matched = map(Bool, ("his_own_work", "from_God", "truthful_messenger", "could_be_matched"))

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
    "A reckoning (23:115, 45:21)": (
        {"the Maker is just": just,
         "nothing the Maker does is aimless": Not(aimless),
         "accounts are not settled in this life": Not(settled),
         "a just Maker leaving accounts unsettled needs a return": Implies(And(just, Not(settled)), return_),
         "no return would make creation aimless": Implies(Not(return_), aimless)},
        return_),
    "From God, so a messenger (2:23)": (
        {"if it were his own work it could be matched": Implies(own, matched),
         "it has not been matched": Not(matched),
         "if not his own work it is from God": Implies(Not(own), revealed),
         "whoever brings God's revelation is a messenger": Implies(revealed, messenger)},
        messenger),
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
