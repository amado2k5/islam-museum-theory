# Method

## How it was made

1. **The Qur'an was read whole for its arguments.** Six readers went through all 6,236 verses in Pickthall's translation and
   recorded every place where the text gives a reason for a claim: 333 arguments, each with its premises, stated and assumed.
   Forty-four more were added later: for steps that had too little behind them, and from two Arabic books on the Qur'an's arguments. With 66
   from the hadith there are 443.
2. **Hadith.** The museum's passage records and al-Nawawi's Forty gave the first layer. The six books and the Muwatta (35,982
   reports with text) were then searched by program, and the writers read chapters that bear on their steps.
3. **Steps and routes.** Arguments with the same conclusion became one step. Each step was given its routes: what a route lists
   is needed together, and one route is enough.
4. **Tests.** The first drawing was tested against Arabic commentaries, creed works, a blind second tagging, and an
   independent attempt by another AI model ([independent-check.md](independent-check.md)). It was redrawn several times.
   Most of the original arrows changed.
5. **The schools' own books** were read on the points where the chain divides: the reports are in `data/checks/`.
6. **The chapters** were written from the sources, and corrected the drawing again where the evidence required it.
7. **Review.** The finished text was attacked for its logic, its citations were audited against the sources, and it
   was read as a traditional scholar, a Shia scholar and a sceptical historian might read it.

Scripture is never typed or generated. Verses are cited by number, checked against the frozen text in the islam.museum
repository, and paraphrased.

## What was checked, and what was not

| Checked | Not checked |
|---|---|
| Every cited verse and hadith number exists (by program) | That every verse and hadith citation is read rightly: 270 were audited by sample. The citations of scholars' books were checked one by one where the book could be opened |
| No circle in any reading (by program) | Whether a scholar would draw these arrows |
| Agreement with a blind second tagging on 80 arguments: 78% on the main root (kappa 0.69), 81% on needing another premise (kappa 0.55) | Agreement with human readers |
| Key verses against Arabic commentaries | Every verse against a commentary |
| Chapters that bear on the steps, in the hadith books | The whole hadith corpus, line by line |

Many Arabic books were read through machine-read scans, which contain errors. Chapters say where a source was seen only through
another author, and mark the few statements for which no source was found.

## What would improve it most

- **Review by scholars**, of more than one school. Nothing else matters as much.
- A Shia reading drawn from its own works, with the imamate in place.
- The arguments re-read from the Arabic.
- Arabic and the museum's other languages.

The site is published at theory.islam.museum when the founder starts a deploy.
