# Open data for a dependency model of Qur'an and hadith arguments

Checked 20 December 2026. Nothing was signed up for, no keys were created and no datasets were downloaded.

**How to read "Checked":** **V** = the page, repository or metadata API was opened today (many pages through a fetch tool that summarises them, so re-read a quoted licence on the page before relying on it). **S** = seen only in search results. "Reasons" = does it help find reasons, causes, conditions or arguments?

**Headline:** no open corpus that annotates the Qur'an's or hadith's *arguments* turned up in these searches. No "QDTB" or Qur'an discourse treebank was found. That is a result of the searches run, not proof none exists. The layer has to be built; the items below supply the raw material.

## Verified

| Resource | Holds | Format and how to get | Licence or terms as stated | Reasons? | Caveats |
|---|---|---|---|---|---|
| [Quranic Arabic Corpus](https://corpus.quran.com/download/) | Word morphology, dependency treebank, ontology (~300 concepts, ~350 relations) | Text download v0.4; asks for an e-mail | "GNU General Public License"; also "CHANGING IT IS NOT ALLOWED"; cite and link the corpus | **Yes, directly:** tags PRP (lam of purpose), CAUS (cause), COND (conditional), RSLT (answer of condition) ([tagset](https://corpus.quran.com/documentation/tagset.jsp)) | Markers only, not which clause supports which. Implicit reasons untagged. Treebank is partial (S: about 11,000 words). No ontology download seen |
| [MASAQ](https://data.mendeley.com/datasets/9yvrzxktmr) | Morphology and i'rab syntax of the whole Qur'an (131K / 123K entries) | CSV 19 MB, JSON 98 MB, SQLite 59 MB | CC BY-NC 3.0 (v6) | Likely (syntactic roles); causal and conditional role tags **not confirmed** | Non-commercial |
| [QurSim and QurAna](http://textminingthequran.com/) | Related-verse pairs from Ibn Kathir with strength 0-2; pronoun-to-referent links | SQL, CSV, XLSX, JSON direct links | Not stated on the page (S: QurSim v0.1 listed as GPL) | Indirect but useful: verse-to-verse edges; pronoun resolution for chaining | "Related" is not "supports". Old (2012). [Filtered QurSim](https://github.com/AlsalehAbdullah/QurSim) has no licence |
| [Asbab al-Nuzul dataset](https://github.com/mostafaahmed97/asbab-al-nuzul-dataset) | Authenticated occasions of revelation, from al-Ali's *Sahih Asbab al-Nuzul* | Markdown, JSON, CSV on GitHub | Repo MIT; rights in the book's text not addressed where I read | Yes: historical occasion per verse | An occasion is not an argument or legal cause. One volunteer's extraction |
| [Tafsir MCP database](https://huggingface.co/datasets/tafsircenter/tafsir-mcp-data) (Tafsir Center) | Tabari, Ibn Kathir, Baghawi, Sa'di, Muyassar, Mukhtasar by verse; asbab for 201 ayahs; roots | One SQLite, ~214 MB | CC BY 4.0, credit tafsir.net; code MIT | Yes, in prose: tafsir states the reasoning; no labels | Check modern works' rights with the publisher |
| [quranlab/quran-tafsir](https://huggingface.co/datasets/quranlab/quran-tafsir) | Many tafsirs (incl. Razi, Qurtubi, Alusi) in 30+ languages | Parquet | "mixed-per-config-terms" | In prose | Read each config's terms; third-party compiler |
| [spa5k/tafsir_api](https://github.com/spa5k/tafsir_api) | 123 tafsirs, incl. English Wahidi | Static JSON, CDN | MIT (repo); one import is CC BY-ND 4.0 | In prose | Repo licence cannot grant rights in the tafsirs |
| [OpenITI](https://zenodo.org/records/18613982) | Premodern Arabic corpus, incl. tafsir and hadith commentary | Zenodo 2025.1.9, ~2.9 GB; [GitHub](https://github.com/OpenITI/RELEASE) | CC BY-NC-SA 4.0 | In prose; broadest source | Large; OCR and tagging quality varies; verse alignment needed |
| [Shamela](https://shamela.ws/) | ~8,000 books, ~7M pages | Desktop app and database; MCP guide linked | No terms seen on home or download page: not stated | In prose | Already used and registered in the repo |
| [altafsir.com](https://www.altafsir.com/) | 150+ Arabic tafsirs, asbab works | Web pages; no API seen | Not stated | In prose | Scraping permission unknown |
| [Tanzil text](https://tanzil.net/docs/text_license) | Qur'an text | Text, XML, SQL | CC BY 3.0; no alteration; credit and link | No | Repo already uses it, frozen |
| [Tanzil translations](https://tanzil.net/trans/) | Translations; Jalalayn, Muyassar | Text, XML, SQL | "non-commercial purposes only" | Little | |
| [QuranEnc](https://quranenc.com/en/home) | Translations in 80+ languages | API, XML, CSV, XLS | Republish with no modification, credit, version number | Little (footnotes) | Not for derived annotation |
| [Quran Foundation API](https://api-docs.quran.foundation/legal/developer-terms/) | Text, translations, tafsir, audio | API with app credentials | No caching over 1 week (with exceptions); no use to "train, fine-tune, evaluate" ML models; no redistribution as data | Tafsir prose | **Poor fit** for building a dataset |
| [QUL (Tarteel)](https://qul.tarteel.ai/resources) | 108 tafsir items, ayah topics, ayah themes, similar ayahs, mutashabihat, morphology | SQLite, JSON; sign-in link shown, need to download not stated | "vary in their copyright status" ([FAQ](https://qul.tarteel.ai/faq)); code MIT | Topics and themes help grouping | Check each resource |
| [Al Quran Cloud](https://alquran.cloud/terms-and-conditions) | Text, translations, audio | API, no key | Free; translators keep copyright; soft rate limit | No | |
| [fawazahmed0/quran-api](https://github.com/fawazahmed0/quran-api) | 440+ translations | JSON via CDN | Unlicense | No | Unlicense cannot clear translators' rights |
| [fawazahmed0/hadith-api](https://github.com/fawazahmed0/hadith-api) | Main collections, several languages, gradings | JSON via CDN | Unlicense | Matn text only | Same rights caveat; provenance of gradings needs checking |
| [hadith-kg (al-Jami')](https://huggingface.co/datasets/emadjumaah/hadith-kg) | 715,790 hadith, 425 books, 577K chains, 49,819 narrators, 20,745 meaning groups, subject tree | SQLite 1.6 GB | CC BY 4.0 | Transmission and topic structure; not matn reasoning | 2017 dump; single uploader; verify rights and accuracy |
| [isnad-graph-lab](https://github.com/larsbx/isnad-graph-lab) | Rebuildable graph over hadith-kg and hadith-api, with places | GitHub | Code MIT; data CC BY 4.0 and Unlicense per README | Isnad only | New project |
| [Sanadset 650K](https://data.mendeley.com/datasets/5xth87zwb5) | 650,986 records from 926 books, narrators separated | CSV 1.4 GB | CC BY 4.0 | Isnad and matn split | Automatic extraction; narrator names not disambiguated (not checked) |
| [LK Hadith Corpus](https://github.com/ShathaTm/LK-Hadith-Corpus) | 39,038 hadith, six books, Arabic and English, isnad/matn split, grades | CSV | **Not stated**; asks for citation | Clean matn is good input | No licence means no clear reuse right |
| [QQ / QH pairs](https://github.com/ShathaTm/Quran_Hadith_Datasets) | Related verse pairs; 310 verse-hadith pairs | CSV | Not stated | Weak Qur'an-hadith edges | Small, built for similarity tests |
| [SemanticHadith V2](https://github.com/A-Kamran/SemanticHadith-V2) | Hadith RDF graph and ontology | TTL, OWL; SPARQL listed (not queried) | CC0-1.0 | Links, not arguments | Coverage not checked |
| [SemanticTafsir](https://github.com/A-Kamran/SemanticTafsir) | Tabari tafsir ontology and RDF graph | GitHub; SPARQL listed (not queried) | MIT | Narrations and citations per verse; no causal relations seen | S: a reviewer could not reach the endpoint |
| [AQQAC](https://archive.researchdata.leeds.ac.uk/464/) | 1,224 Qur'an question-answer pairs, question particles | XML, XLSX, 1 MB | CC BY 4.0 | "Why" questions, if filtered (not inspected) | Partial release |
| [Wikidata](https://www.wikidata.org/wiki/Wikidata:Licensing) | Entities and identifiers | SPARQL, dumps | CC0 | No | Qur'an and hadith coverage not measured |

## Seen only in search, or blocked

| Resource | What was seen | Status |
|---|---|---|
| [sunnah.com API](https://sunnah.com/developers) | Key requested through a GitHub issue; no offline dump yet | **S**: site returned 403 to the fetch. Data licence not found. [API code](https://github.com/sunnah-com/api) repo (V) shows no licence |
| [dorar.net API](https://dorar.net/en/api-services/terms) | Attribution; show each hadith with its grading; no bulk download or full storage; cache 24-48 h; key on server; 60 requests a minute | **S**: site returned 403 |
| [Semantic Quran RDF](https://aksw.org/Projects/SemanticQuran) | Translations in 43 languages as RDF, 2015 | **S**: licence and working download not confirmed |
| Qurany topic corpus | Verses tagged by topic | **S**: old site returned a server error |
| [Multi-IsnadSet](https://pmc.ncbi.nlm.nih.gov/articles/PMC11096860/) | Sahih Muslim chains as a Neo4j graph | Article listed CC BY (V); dataset page not found |
| [QurSci-Onto](https://aclanthology.org/2026.abjadnlp-1.22.pdf) | 194 verses, 260 tafsir records, a causal-temporal graph layer | **S**: no download seen. Scientific-exegesis framing |
| [Leeds Arabic Discourse Treebank](https://aclanthology.org/L10-1332/) | 5,651 discourse connectives with relations, news text | **S**: not Qur'anic; a ready relation scheme to adapt |
| Alsaleh's QuranRel ([thesis](https://etheses.whiterose.ac.uk/id/eprint/37334/)) | New verse-relation corpus, 2025 | **S**: no download seen |
| Itqan community | Lists Qur'an developer resources | Page failed to load; no list read |

## Short notes

- **Licences against the museum's own** (data CC0, prose CC BY-SA): NC sources (MASAQ, OpenITI, Tanzil translations) and GPL or no-change terms (Corpus) can inform private analysis, but check before putting their records into `data/`. CC BY needs attribution. This is not legal advice.
- **Qur'an text:** repository rule is Tanzil frozen files only. Join every outside dataset by sura:aya (and word index) and do not import its copy of the text. Word segmentation differs between sources.
- **Before any download:** look the item up in `docs/library/harvest-register.yaml`. A search of it for these sources showed Shamela and OpenITI-derived entries, none of the other datasets named here.
- **Tafsir reasoning** stays one exegete's reading. A dependency edge should record who said it, so disagreements sit side by side.

## Three to fetch first

1. **Quranic Arabic Corpus morphology.** The only source found that marks purpose, cause, condition and result across the text. It gives a first list of candidate edges. It asks for an e-mail address, so a person has to do that step.
2. **QurSim and QurAna** (textminingthequran.com). Small, direct files: verse-to-verse links from Ibn Kathir and resolved pronouns, both needed to chain an argument across verses. No licence on the page, so ask the authors before redistributing.
3. **Tafsir Center SQLite** (CC BY 4.0). Classical explanations already aligned by verse, to label each candidate edge as a reason, condition or evidence, and attribute it. 214 MB.

For hadith, start later with fawazahmed0 matn or the LK split (licence permitting), and hadith-kg for grouping parallel narrations.
