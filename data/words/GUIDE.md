# How the theory is translated

The translated page says exactly what the English page says: every claim, reason, doubt, objection, source and page number, in the same order, with the same headings, lists and
tables. Nothing is added, softened, shortened or decided. It should read as if an educated native writer had written it for general readers: plain words, short sentences, no English
shapes carried over. Arabic has its own guide, `data/ar/GUIDE.md`; every other language has a `data/<lang>/GUIDE.md` with its fixed words.

## Never

- **Never write the words of a verse or a hadith**, neither in Arabic nor in any published translation, and do not translate a verse yourself into something that looks like a quotation.
  The English paraphrases, so paraphrase too, in your own plain words, without quotation marks, and keep the reference: `(52:35-36)`. Where the English quotes Pickthall, give the sense and
  leave out the remark that the words are his. Single Qur'anic terms are fine.
- **Never invent a quotation.** Where the English quotes an Arabic author, give the sense as reported speech without quotation marks, unless it is a term. Quotation marks are only for words translated from an
  English author, for a term, for an objection put in a reader's mouth (as in the English), or for a title.
- **No honorifics at all**, for the Prophet, for God or for anyone: not in full, not as an abbreviation, not as a sign. Write the language's plain words for the Prophet, Muhammad and God, without Hazrat, Hz., Hadrat, Baginda and the like.
- No rulings, no preaching, no praise, no "we Muslims". The voice describes: the Ash'aris hold that...
- No em dashes.

## Keep exactly

- Every number as digits 0-9 and in the same form: verses `52:35-36`, hadith `Bukhari 3276`, volumes `1/183-187`, dates `(d. 1111)`. Centuries take the language's own form (siglo IX, IXe siècle). Only the small word before it is translated (p., vol., d., no.). A number written
  as a word stays a word, and digits stay digits. A decimal keeps the English point.
- Every step id (`Q10`, `H05`) wherever the English has one, with the step's name from `data/<lang>/steps.yaml` word for word.
- Every markdown link with its address unchanged, bold, italics, lists, tables and headings, line for line.
- In the Sources section, titles and authors stay as they are in the English; only the words around them are translated. In Urdu, names of Muslim authors and Arabic titles are written in Urdu script everywhere.
- In the text, names of people and Arabic terms take the spelling an educated reader of the language expects (Turkish: Gazâlî, Mu'tezile; French: al-Ghazali, mu'tazilites), the same everywhere. The guide of the language fixes them.
- Where the English explains an Arabic word to English readers, rewrite the remark so that it makes sense in the language, and lose nothing else.

## Check

`.venv/bin/python scripts/check_translation.py docs/<lang>/steps/Q10.md` compares numbers, step ids, links and structure with the English. Fix the page until it passes.
In Urdu also `.venv/bin/python scripts/check_quotes.py --museum ~/islam-museum --hadith /Volumes/exmicroSD/hadithapi docs/ur/steps/Q10.md`: no run of scripture may stand in the page.
