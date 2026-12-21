# How the Arabic pages are written

The Arabic page says exactly what the English page says: every claim, reason, doubt, objection, source and page number, in the same order, with the same
headings, lists and tables. Nothing is added, softened, shortened or decided. It should read as if an educated Arab writer had written it: clear modern standard
Arabic, short sentences, no word-for-word English shapes. Use the scholars' own terms where Arabic has them.

## Never

- **Never write the words of a verse or a hadith.** Not even two or three words in a row that you know are its words. The English paraphrases, so paraphrase too, in
  plain modern Arabic, and keep the reference: `(52:35-36)`. Never use ﴿ ﴾, and never put a verse or a hadith in quotation marks. Single Qur'anic terms are fine (العهد، الفطرة).
- **Never invent an Arabic quotation.** Where the English quotes an Arabic author in English words, you do not have his Arabic. Give the sense as reported speech without
  quotation marks: يقول الغزالي ما معناه إن... Quote marks «» are only for words translated from an English author, for a term, or for a title.
- **No honorifics at all**: no ﷺ, صلى الله عليه وسلم, عليه السلام, رضي الله عنه, رحمه الله, سبحانه وتعالى, عز وجل. Write النبي، محمد، الله.
- No rulings, no preaching, no praise. No "نحن المسلمين". The voice describes: يرى الأشاعرة أن...
- No em dashes. Use the Arabic comma ، semicolon ؛ and question mark ؟.

## Keep exactly

- Every number as digits 0-9 and in the same form: verses `52:35-36`, hadith `Bukhari 3276` becomes `البخاري 3276`, pages `p. 30` becomes `ص 30`, `pp. 12-14` becomes `ص 12-14`,
  volumes `1/183-187`, dates `(d. 1111)` becomes `(ت 1111م)`. A number written as a word stays a word (three routes: ثلاثة طرق), and digits stay digits.
- Every step id (`Q10`, `H05`) wherever the English has one, with the step's Arabic name from `data/ar/steps.yaml` word for word: `للعالم صانع (Q10)`.
- Every markdown link with its address unchanged, bold, italics (`*...*`), lists, tables and headings, line for line.
- Titles of Arabic books in Arabic, in italics: *الاقتصاد في الاعتقاد*. Titles of English and other Western works stay in Latin letters, and so do their authors' names in the source list; in the text give the name in Arabic
  with the Latin once: كويونن (Kojonen). `Shamela 9217` is `الشاملة 9217`, `Turath 242` is `تراث 242`.
- Common transliterated terms go back to the Arabic: *sani'* الصانع, *fitra* الفطرة, *dawr* الدور, *qiyas* القياس. Where the English explains an Arabic word to English readers ("The Arabic for maker is *sani'*"), rewrite it so that it makes
  sense in Arabic, and lose nothing else.

## Fixed words

First line `# Q10. There is a Maker` becomes `# Q10. ` and the Arabic name. `**Claim.**` is `**الدعوى.**` followed by the chapter's own claim sentence in Arabic.

| English | Arabic |
|---|---|
| What it means | معناها |
| What it rests on | علامَ تقوم |
| Evidence in the Qur'an | أدلتها في القرآن |
| Evidence in hadith | أدلتها في الحديث |
| How scholars have argued it | كيف احتجّ لها العلماء |
| Where Muslims differ | أين يختلف المسلمون |
| Objections and answers | اعتراضات وأجوبة |
| What rests on it | ما يقوم عليها |
| Sources | المصادر |
| Answer. / Still open. | الجواب. / يبقى مفتوحًا. |
| step / route / reading | خطوة / طريق (ج طرق) / قراءة |
| trunk / hinge / ground | جذع / مفصل / أرض |
| Maker | الصانع |
| claim / premise / conclusion | دعوى / مقدمة / نتيجة |
| the text / the messenger / the challenge | النص / الرسول / التحدي |
| sign (miracle) | آية, معجزة where the theologians' term is meant |
| report / mass transmission | خبر / التواتر |
| Ash'ari, Maturidi, Mu'tazili, Athari, Imami | الأشعرية، الماتريدية، المعتزلة، الأثرية، الإمامية |
| theologians / jurists | المتكلمون / الفقهاء |
| Qur'an, as cited, read in the Tanzil text with Pickthall's English; paraphrased here unless marked as his. | القرآن، كما أُحيل إليه، مقروءًا في نص تنزيل ومعه ترجمة بكثال الإنجليزية؛ والمعاني هنا بعبارتنا ما لم يُذكر غير ذلك. |
| machine-read scan | نسخة مصوّرة مقروءة آليًا |
| digital texts, cited by verse | نصوص رقمية، يُحال إليها بالآية |
| Opened for this chapter: | رُجع إليها لهذا الفصل: |
| Also cited, from readings made for other parts of this theory: | ويُحال أيضًا إلى ما قُرئ لأجزاء أخرى من هذه النظرية: |

## Check

`.venv/bin/python scripts/check_translation.py docs/ar/steps/Q10.md` compares numbers, step references, links and structure with the English. Fix the page until it passes. Where the English shape cannot be kept
for a good reason, say so in your report.

`.venv/bin/python scripts/check_quotes.py --museum ~/islam-museum --hadith /Volumes/exmicroSD/hadithapi docs/ar/steps/Q10.md` finds runs of words that stand in the Qur'an or in a hadith. Reword each one until
it finds nothing: use other verbs and nouns, another order, the third person, and tell what the verse says instead of echoing it. Do not dodge the check by changing one letter or dropping a word in between:
the sentence should be plainly modern Arabic prose. Keep the meaning, the reference and every number. A match that is ordinary Arabic and not an echo is still reworded, as that costs nothing.
