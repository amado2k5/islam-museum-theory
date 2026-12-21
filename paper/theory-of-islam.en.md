# What Rests on What: Islam as a Dependency Graph

*A white paper of the Theory of Islam project, islam.museum. Version 1.0, December 2026.*

**Status.** This paper and the work it describes were made by AI models (chiefly Anthropic's Claude) from the sources, under the direction of the founder of islam.museum. **No scholar has reviewed them, and the paper has not been peer reviewed.** It gives no religious rulings and does not judge whether Islam is true.

## Abstract

Can a religion be set out the way a theory is set out in mathematics or physics, so that anyone can see what each claim rests on and what would be lost without it? And if Islam is set out like that, does everything hang from one first principle? Muslim theologians have worked on parts of this question for a thousand years. We gather their answers, and the Qur'an's own arguments, into one structure that can be tested. AI models read all 6,236 verses of the Qur'an (in English translation, with key verses checked against Arabic commentaries) and recorded each place where the text gives a reason for a claim. Together with arguments from hadith, this gave 443 arguments. From them, and from the books of the theologians, we built a graph of 81 claims joined by 141 routes, with six readings that follow different schools and starting points. No reading contains a circle. In the order in which its claims can come to be known, Islam does not hang from a single principle of its own. It stands on two lines of argument, one from the world to a Maker, and one from a man and a text to a claim of being sent. They meet at one hinge, that Muhammad was sent and the text is from God, and most of what is distinctive in belief, worship and conduct lies beyond it. The schools differ less in the claims than in the arrows between them, above all in how it is known that God does not deceive. Weak joints are named. All data and code are open.

**Keywords:** Islam; Qur'an; kalam; argument mapping; dependency graph; AND/OR graph; epistemology of religion; digital humanities; computational theology; large language models

## 1. The question

Someone who meets Islam for the first time meets it as a list: articles of faith, pillars, rules, stories. A list does not show what stands on what. The question of this paper is simple to state. *If you take one claim away, what else loses its support?*

The question is not foreign to the tradition. The Qur'an often gives a reason for what it says. The theologians ordered the creed so that some articles leaned on others already proved, and they had a name, *dawr*, for the fault of proving a thing by what depends on it. What has been missing, as far as we could find, is one structure that runs from the first premises to worship and conduct, holds the schools' different orders side by side, and can be tested by a program and corrected by anyone.

We ask two things.

1. Can the claims of Islam be ordered by dependence, with no circle, from the Qur'an first, then hadith, then later scholars?
2. If so, is there a single claim on which all the others depend?

## 2. What came before

We owe the idea to others, and state the debts before the results.

**In the kalam tradition.** Al-Halimi (d. 1012) drew five articles about God from the first half of the testimony of faith (*al-Minhaj*, 1/183-187). Al-Ghazali (d. 1111) divided what is not self-evident into what is known by reason and not by revelation, what is known by revelation and not by reason, and what is known by both (*al-Iqtisad*, p. 115). Ibn al-Hanbali of Damascus (d. 1236) gathered the Qur'an's own arguments and set them in the order of a creed. Al-Iji (d. 1355), with al-Jurjani's commentary, gave the rule against circles its sharpest form: that there is a Maker who knows, has power and chooses must be proved by reason, since to prove it by the report would be a circle, while His being one can be learned from the report (*al-Mawaqif*, 1/205). Al-Sanusi (d. 1490) made a linked chain of proofs out of the whole creed and then unfolded it all from the testimony, by way of a single definition: God needs nothing, and everything needs Him. So neither starting from the Qur'an's own arguments, nor ordering the creed by dependence, nor deriving it from one principle is new.

**In modern scholarship.** Zahir al-Alma'i's thesis on argument in the Qur'an (1979) is the fullest Arabic study we read. In English the closest earlier study is Rosalind Ward Gwynne's *Logic, Rhetoric, and Legal Reasoning in the Qur'an* (2004). She finds more than thirty kinds of argument and holds that all rest, directly or at a remove, on the covenant (p. 205). She sorts arguments by form. She does not order them by what depends on what, nor test what falls without the covenant. Muhammad Baqir al-Sadr (d. 1980) argues inductively for the Maker and, separately, for the messenger, which gives two starting points, as here. Others have sought the unity of the text in different places: Farahi and Islahi in the arrangement of the suras, Izutsu in a network of key words centred on *God*, Fazlur Rahman in a moral outlook. These answer other questions.

**In computing.** The nearest neighbour in method is a 2026 preprint by S. A. A. Almodarresieh, which proposes to break a claim into an argument graph, label why each part of it is uncertain, and let a score of fragility spread through the graph. It names kalam as its first test case, but it presents no finished graph of kalam and says that its framework has yet to be validated. It does not take the Qur'an as its source. Outside Islam, Spinoza's *Ethics* has been drawn as a dependency graph and checked for circles by machine, and Gödel's ontological argument has been verified by computer. Knowledge graphs of the Qur'an, hadith and commentary exist, but the ones we found record entities, topics and interpretations, not premises and conclusions.

**What we do not claim.** Our search covered Google, Google Scholar, Google Patents and GitHub in English and Arabic, together with a deep-research report by another AI model. It was a first search and not a systematic review. We found no earlier work that maps the arguments of the whole Qur'an as one dependency graph, carries it on through hadith to conduct, and tests it. That is not proof that none exists.

## 3. Method

### 3.1 What the graph is made of

- A **step** is one claim, worded so that nearly all the schools can accept the words. There are 81: 53 drawn from the Qur'an (Q), 18 that hadith adds (H) and 10 that later scholars made explicit (O).
- A **route** names the earlier steps that one argument for a step uses *together*. Forty-five steps have more than one route, and any one is enough. This makes the structure an AND/OR graph: within a route every need must hold (AND), and between routes one suffices (OR).
- A **reading** is a choice of which routes are admitted. Four gather the routes found in the authors read for one school: Ash'ari, Maturidi, Mu'tazili and Athari. One follows the Qur'an's own arguments and fills their gaps from the theologians. One asks what changes for a reader today, who was not there.

"Rests on" always means *in the order of coming to know*. It does not mean that one thing causes another, or matters more than another.

### 3.2 How it was built

1. *The Qur'an, whole.* Six AI readers went through all 6,236 verses in Pickthall's translation and recorded every place where a reason is given for a claim, with its premises, stated and assumed: 333 arguments. Forty-four were added later, some of them from two Arabic books on the Qur'an's arguments.
2. *Hadith.* Sixty-six arguments were recorded from hadith. The six books and the *Muwatta* (35,982 reports with text) were searched by program, and the chapters that bear on the steps were read.
3. *Steps and routes.* Arguments with the same conclusion became one step, and each was given its routes.
4. *The schools' own books* were read at the points where the order divides.
5. *A chapter for every step* sets out what it means, what it rests on, its evidence, how scholars argued it, where Muslims differ, the strongest objections, and what rests on it. Writing the chapters corrected the graph many times. Most of the first arrows were changed.

Scripture was never generated by a model. Verses are cited by number, checked by program against a frozen Arabic text, and paraphrased.

### 3.3 The test

Let a step *hold* if at least one of its admitted routes has all its needs holding. A step with an empty route holds by itself. To test a step, we reject it, recompute which steps still hold, and count those that no longer do. This is done for each step in each reading. We also checked, by program, that no reading contains a circle and that every step a reading admits can be reached in it.

## 4. Results

### 4.1 The shape

**No reading contains a circle.** What the proof of the text rests on is never proved from the text by any arrow that is drawn.

The steps gather into two trunks and a hinge.

- **The first trunk** begins with a world that is there, ordered, and could have been otherwise. It leads to a Maker who was not made, has the knowledge and power to make the world, needs nothing, has no defect, and acts by will.
- **The second trunk** begins with a claim about history. Muhammad recited the Qur'an, said that God had sent him with it, and challenged those who denied it to produce its like. The argument is that he did not compose it, that no human being could have, and that no other hidden agent did. By itself this says only what the text is *not*.
- **The hinge** is where they meet. If there is a Maker who can address people, and a text that comes from no creature appears with a man's claim to be sent, then he was sent, and the text is from God.

Beyond the hinge, claims can be known because they are reported: the covenant, angels and scriptures and the Last Day, worship, justice between people, forgiveness, the Prophet's example, and the inward life. The chain ends with people who believe, worship God alone, do right by one another, turn back when they fail, and arrive at peace with God.

![The whole graph. The ground is at the foot, the two trunks rise from it, and they meet at the hinge. Points are steps and lines are needs.](/paper/figure-1.png)

*Figure 1. The whole graph, in the reading that follows the Qur'an's own arguments. The ground lies at the foot. The two trunks rise from it and meet at the hinge. An interactive version is at theory.islam.museum.*

### 4.2 What is lost when a step is rejected

*Table 1. How many of the other 80 steps lose every route if one is rejected. (The Ash'ari and Athari readings hold 80 steps in all, since each denies one.)*

| Rejected step | Qur'an's arguments | Ash'ari | Maturidi | Mu'tazili | Athari | A reader today |
|---|---|---|---|---|---|---|
| People can perceive and understand | 80 | 79 | 80 | 80 | 79 | 80 |
| An ordered, providing world is there | 55 | 56 | 48 | 55 | 48 | 55 |
| There is a Maker | 51 | 46 | 51 | 51 | 51 | 45 |
| Muhammad recited this text, claimed it, and challenged | 37 | 45 | 38 | 38 | 38 | 37 |
| No other hidden agent produced the text | 32 | 40 | 33 | 33 | 33 | 32 |
| The Maker does not deceive | 32 | 39 | 33 | 33 | 33 | 32 |

In the reading from the Qur'an's own arguments, 32 steps need both trunks. Rejecting the Maker leaves untouched the fact that a man recited this text and made this claim, and rejecting that fact leaves the Maker untouched.

The figures need care. Every step on the only path to the hinge scores about thirty, because that many steps come after it. They show what lies on that path. They are not degrees of importance, and they would change if later steps were cut more finely.

### 4.3 Is there one root?

It depends on which order is meant, and three are often confused.

1. **The order of being: one root.** Muslims hold that everything that exists depends on God. That is not a step reached at the end of an argument, but the source of there being anything to argue about.
2. **The order of meaning and obligation: arguably one.** Gwynne's covenant and al-Sanusi's definition are claims of this kind. Much of what the text *asks* does take its force from there.
3. **The order of coming to know: two trunks and a hinge.** One step does lie beneath everything, that people can perceive and understand. But it lies beneath every claim about anything, and nothing follows from it alone. Above it, no argument from the world reaches *this* messenger, and the historical fact alone reaches no Maker.

So in the order of coming to know, Islam does not hang from one step that belongs to it. This agrees with the rule of al-Iji. In every reading, what the first trunk gives to the hinge is a Maker with knowledge, power and will, and in none is it God's oneness. That is not an independent confirmation, since the arrows were drawn after reading his school. Nor does it lessen the place of oneness as the heart of the creed: al-Iji's rule, and this graph, concern the order of knowing only.

### 4.4 Where the schools part

The schools part less over the claims than over the arrows, and many of the disputed arrows gather at one question: *how is it known that God does not deceive?*

- **Because deceit is wrong**, for any agent, and one who knows this and needs nothing does not do it (the Mu'tazili handbook read here, the Imami works, and al-Maturidi himself).
- **Because deceit is a deficiency**, and God has none (al-Razi, Ibn al-Humam, Ibn Taymiyya).
- **Because God's inner speech agrees with His knowledge** (al-Juwayni, al-Ghazali and al-Sanusi, each in his own form).

What an author's structure then depends on differs greatly. On the routes each one uses, as we have drawn them, rejecting the step that people know justice from harm before they are told costs al-Maturidi 42 steps, the Mu'tazili handbook 43, and al-Ghazali, al-Razi and Ibn Taymiyya one each. The old dispute about whether reason knows good and evil is therefore not a side question. For some authors most of the structure rests on it, and for others almost nothing does. The line does not simply divide Sunnis from Mu'tazilis.

### 4.5 Where the chain is weakest

1. **Dependence comes to an end.** Why can the line of causes not go back for ever, or the world be a brute fact?
2. **No other hidden agent produced the text.** Nothing observable settles it, and no route to the hinge that we could draw goes round it.
3. **The challenge went unanswered**, and from there, **the text is beyond human power.** The first is a negative, and historians doubt that it can be shown. For the second there is no agreed measure.
4. **He was not mistaken.** What was known of him tells against lying. It does not exclude sincere error.
5. **The Maker does not deceive.** Every route to it is rejected by someone within the tradition.
6. **The suffering of the innocent**, which presses on wisdom and justice together.
7. **For a reader today, transmission.** What reached us in mass is the text and the claim. It is not the judgement that the challenge went unanswered.

Read by the evidence alone, the hinge is best described as an inference to the best explanation. How strong it is depends on what a person already grants, above all whether there is a Maker who might speak. Many theologians hold instead that certainty follows once the sign is recognised.

## 5. How far the result can be trusted

**A second tagging.** A second AI reader, without seeing the first result, sorted a sample of 80 arguments. It agreed on the main root in 78% (Cohen's kappa 0.69) and on whether another premise was needed in 81% (kappa 0.55). Agreement between models is not agreement with human readers, which was not measured.

**An independent attempt.** Google's Gemini was asked, in a new chat and without seeing this work, to build such a theory from first principles. It reached 18 steps in what it called a "two-trunk Y-graph" that merges at prophethood, and it too named God's not deceiving as a hidden premise. Three of its steps were missing here and were added. Two models that learned from much of the same writing agreeing is worth something, and is not proof.

**Sensitivity.** Each needed step was removed from each route in turn, 181 to 198 trials in each reading. In four of the six readings the Maker still carries at least 43 steps whichever arrow is removed. In the Ash'ari reading and for a reader today, one removal can cut its weight to 10 or 13, because another proof then stands in for it. The figures for the second trunk and the hinge are fragile: one arrow removed at the narrowest place takes them close to nothing.

**Logic.** Seven key inferences were written as propositions and checked with a solver (Z3). All are valid, and in each every premise is needed. This says nothing about whether the premises are true. It shows which ones an objector has to deny.

**Attack.** Gemini was then asked three times to attack the claims, the central chapter and every link. Its criticism changed the wording in seven places and the graph in four. The rejected points are published with the reasons.

## 6. Limits

- **No scholar has reviewed this work.** Nothing else limits it as much.
- **The Qur'an was read in one English translation.** A reading of the Arabic would find arguments that this one missed.
- **There is no separate Shia reading.** The Imami works consulted follow nearly the Mu'tazili order up to the hinge, but for a Twelver Shia the imamate belongs among the principles of the religion, and a full reading would place it there.
- **A "school" is a simplification.** No single author need hold every route in his school's reading.
- **Choices were made.** Someone else could cut the steps differently or move an arrow. The program sees only the arrows that are drawn. It cannot see a circle hidden in a premise that is not.
- **Many Arabic books were read in machine-read scans**, which contain errors. Of the citations of verses and hadith, 270 were audited by sample. That every number exists was checked by program.
- **An order of reasons is not an order of lives.** Most people come to faith through family, community, recitation or need. Ibn Taymiyya and others hold that the heart already knows its Lord. A step with few arrows is not a weak belief, and may be the one that a person lives by.

## 7. What it is for

For someone new to Islam, the graph shows the religion as a structure and not a list. A believer can see where each teaching stands and how scholars reached it, and a critic can say exactly which step they refuse, and see what goes with it. For scholars it is an open object to correct: every step, route and argument is a line in a text file, with its source. We think the same method could be used for other traditions, and that comparing the shapes would be worth doing.

The next steps are plain: review by scholars of more than one school; a Shia reading drawn from its own works; the arguments read again from the Arabic; and agreement measured against human readers.

## Data, code and licence

The interactive graph, a chapter for each of the 81 steps, the method, the tests and the objections are at [theory.islam.museum](https://theory.islam.museum/). The whole dataset is one file, [theory.islam.museum/data/theory.json](https://theory.islam.museum/data/theory.json). Sources, code and corrections are at [github.com/amado2k5/islam-museum-theory](https://github.com/amado2k5/islam-museum-theory). Text is CC BY-SA 4.0, data CC0 1.0, code MIT.

## How AI was used

AI models did the reading, the drafting, the graph, the code and this paper, under a human's direction. They can misread a source, and can agree with each other and be wrong. That is why every claim carries its source, why scripture is cited and not quoted from a model's memory, and why the work is published as something to be corrected. The founder of islam.museum set the question and the rules, supplied books, and is responsible for its publication.

## References

- al-Alma'i, Zahir. *Manahij al-jadal fi al-Qur'an al-karim*. 3rd ed., 1404/1984 (first printed 1399/1979).
- Almodarresieh, S. A. A. "A Fragility-Aware Argumentation Framework for Epistemic Risk Propagation: Formalization and a Case Study in Kalam Reasoning." Preprint, 2026. philarchive.org/rec/ALHAFA-4.
- Benzmüller, Christoph, and others. Computer verification of Gödel's ontological argument. *(Catalogue entry only.)*
- al-Ghazali. *al-Iqtisad fi al-i'tiqad*. Shamela 9217.
- al-Ghazali. *al-Qistas al-mustaqim*. English translation, ghazali.org.
- Gwynne, Rosalind Ward. *Logic, Rhetoric, and Legal Reasoning in the Qur'an: God's Arguments*. RoutledgeCurzon, 2004.
- al-Halimi. *al-Minhaj fi shu'ab al-iman*.
- Ibn al-Hanbali, Nasih al-Din. *Istikhraj al-jidal min al-Qur'an al-karim*. Ed. Zahir al-Alma'i. 2nd ed., 1401/1981.
- al-Iji, 'Adud al-Din. *al-Mawaqif*, with the commentary of al-Jurjani.
- Izutsu, Toshihiko. *God and Man in the Koran*. 1964. *(Through a review article.)*
- Kojonen, Erkki. "On Literary Miracles and Social Credibility." *Religions* 16, no. 10 (2025): 1319.
- al-Maturidi. *Kitab al-Tawhid*. Ed. Khulayf. Shamela 6365.
- Mir, Mustansir. *Coherence in the Qur'an*, on Farahi and Islahi. *(In part.)*
- Rahman, Fazlur. *Major Themes of the Qur'an*. *(Through summaries.)*
- al-Razi, Fakhr al-Din. *Mafatih al-ghayb*.
- al-Sadr, Muhammad Baqir. *The Revealer, the Messenger, the Message*. Tr. Mahmoud Ayoub. 2nd ed. Tehran: WOFIS, 1986.
- al-Sanusi, Muhammad ibn Yusuf. *Umm al-barahin*, with his own commentary, *Sharh al-'aqida al-sughra*. Damascus: Dar al-Taqwa.
- *Sharh al-Usul al-khamsa*. Ed. 'Uthman.
- "Spinoza's *Ethics*", machine-checked dependency graph. axiomalang.org/spinoza-ethics.

Works marked in brackets were seen only as described. The chapters at theory.islam.museum give the full sources of each step, with pages.
