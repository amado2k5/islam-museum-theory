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
own, human, hidden, revealed, sent = map(Bool, ("his_own", "another_human", "hidden_agent", "from_the_Maker", "he_was_sent"))
honest, faithful, true_, lacks_nothing, deceit_is_defect = map(
    Bool, ("does_not_deceive", "passed_it_on", "message_is_true", "lacks_nothing", "deceit_is_a_deficiency"))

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
    "The hinge, by the sign (2:23, 17:88)": (
        {"it is from him, another human, another hidden agent, or the Maker": Or(own, human, hidden, revealed),
         "it is not his": Not(own),
         "it is no other human's": Not(human),
         "it is no other hidden agent's": Not(hidden),
         "what comes from the Maker with his claim to be sent confirms him": Implies(revealed, sent)},
        sent),
    "From sent to true (4:87)": (
        {"he was sent by the Maker": sent,
         "the Maker does not deceive": honest,
         "he passed the message on as he received it": faithful,
         "what an honest sender sends and a faithful messenger delivers is true": Implies(And(sent, honest, faithful), true_)},
        true_),
    "Does not deceive, because it is a deficiency": (
        {"God lacks nothing": lacks_nothing,
         "deceit is a deficiency": deceit_is_defect,
         "one who lacks nothing has no deficiency, so does not do what is one": Implies(And(lacks_nothing, deceit_is_defect), honest)},
        honest),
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
