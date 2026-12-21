# A theory of Islam, as a chain of dependent steps

**Status: first draft, 20 December 2026. A research model, not a ruling and not a proof.** It was drafted by AI agents
and no scholar has reviewed it. "Depends on" means: this step, as modelled here, needs those steps first. Someone else
could draw the arrows differently, and several should be argued about ([gaps.md](gaps.md)).

## The short answer

**Is there one theory on which all the others depend?** Not one that carries everything alone. There is one trunk and
a small set of roots.

- **The trunk: there is one Maker.** Once that step is in place, almost every later step hangs from it. In the current
  model 42 of the 57 nodes depend on it.
- **The roots it stands on, and the roots beside it**, which do not follow from it: claims need a warrant; people can
  perceive and understand; there is an ordered world; nothing makes itself; people know justice and harm; there are
  observable facts about the messenger and the text. A further one, the inborn turn to God, is modelled as a second
  support for the Maker, not a requirement.
- **The hinge: this text is from God, so the one who brought it is a messenger.** A wise and just Maker makes guidance
  expected; it does not by itself show that this book is that guidance. That needs its own evidence. Everything about
  worship and law comes after this hinge.

Two orders should not be confused. In the **order of being**, as Muslims hold it, everything depends on God. In the
**order of knowing**, which this model draws, a person needs to perceive and reason before reaching that conclusion.

## The chain in one line

warrant and perception → a world that did not make itself → a Maker → one → all-knowing → wise → just and merciful →
people are answerable → guidance is to be expected → messengers → a text not of his making → from God, so he is a messenger → belief, worship and
justice → life as a test → a Last Day → God's pleasure.

The full list, level by level, is [layers.md](layers.md), generated from the data.

## Layer 1: the Qur'an

Six readers went through all 6,236 verses of an English translation (Pickthall) and recorded every place where the
text gives a reason for a claim. They recorded **333 arguments** (`data/quran-arguments/arguments.yaml`), each with its
premises and verses; all are filed under the Qur'an nodes (32 in all).

| What each argument mainly rests on (the reader's tag) | Arguments |
|---|---|
| One Creator | 117 |
| Moral order | 92 |
| Revelation | 87 |
| Knowledge and reason | 37 |

206 of the 333 (62%) were marked as needing at least one premise beyond "one wise Creator". These tags are model
judgments made by six separate readers, so read them as indications, not measurements.

**A blind second tagging** of 80 arguments drawn at random agreed on the main root 78% of the time (Cohen's kappa
0.69), and on "needs another premise" 81% of the time (kappa 0.55). The second rater found more arguments needing
another premise (63 of 80, against 52), so the finding that one Creator does not carry everything held up. Both raters
are the same kind of AI model; agreement between them is not agreement with scholars.

What the Qur'an's own arguments mostly do: point at creation and provision and ask for thanks; argue that a second god
would be impossible or useless; argue from first creation to resurrection; argue from justice to a reckoning; warn from
the fate of earlier peoples; and answer objections to the messenger.

## Layer 2: hadith

One reader went through the hadith passage records held in the museum (Bukhari and Muslim) and al-Nawawi's Forty, and
kept **59 entries** of structural weight (`data/hadith-arguments/arguments.yaml`), filed under 18 nodes
(`data/hadith/nodes.yaml`). This is a selection, not the whole hadith corpus.

What hadith adds that the Qur'an layer lacks:

- **The architecture**: practice, faith and excellence, and practice standing on five things.
- **The Sunna as shown**: how to pray and perform the rites, not only the command to.
- **Intention**: a deed is weighed by what it is done for.
- **Rules for doubt and reports**: keep to what is certain, the claimant brings proof, judge a report by its chain.
- **Operating rules**: no invented rites, what excuses, the sufficient minimum, no harm, lawful income.
- **More detail of the unseen**, some of it read differently between schools.

Hadith adds branches, and no new root was found. A later search of the full six books and the Muwatta (35,982 reports
with text, about 5% of them read) changed the model in one important way: **how a report is accepted** has to come
before anything learned from reports, so it is now its own step. It also added love of God and the Messenger,
knowledge, and community and authority (`data/checks/hadith-sweep.md`). Some reports also rank duties ("the head of the
matter"), which this model cannot yet draw.

The Nawawi numbers were checked on secondary sites, not on a primary edition; verse links suggested by the reader were
not checked and are not used.

## Layer 3: later works

Seven steps that later scholarship states explicitly (`data/others/nodes.yaml`): the three channels of knowledge, mass
transmission, al-Ghazali's balances of inference, proofs from possibility and origination, the five necessities the
law protects, the extension of rules to new cases, and the confirming sign. One of them matters for the whole chain: **a reader today did
not witness the messenger**, so the facts about him and his text reach us only through transmission.

## The compression

The report known as the hadith of Gabriel (Muslim 8) arranges the religion as **islam** (practice), **iman** (belief)
and **ihsan** (doing it as though you see God). In this model those are not three starting points but the three faces
of the final step: what is believed, what is done, and how.

## Views, labelled

- **Sunni, on the starting point.** Theologians of the kalam schools commonly begin from reasoning about the world;
  others, notably in the Athari tradition associated with Ibn Taymiyya, hold that the inborn disposition already knows
  God and reasoning serves it. The model shows both supports for the Maker.
- **Classical works start in different places.** al-Tahawi's creed opens on oneness; its commentator Ibn Abi al-Izz
  names the testimony of faith, not reasoning, as the first duty; al-Ghazali's treatment of the sciences puts kalam
  first, starting from the existent; al-Ibana and Lum'at al-I'tiqad start from revealed authority. The order here is
  one of knowing, not of duty. (From selective reading of scanned editions; page citations still to be added.)
- **Shia** works usually list five principles of religion (oneness, justice, prophethood, imamate, return). This model
  follows the Sunni frame and has no node for the imamate.
- **Non-Muslim academic study** describes how these beliefs and arguments arose and relate, without granting that the
  conclusions are true. Steps marked "revelation" are exactly those such a reader need not accept.
