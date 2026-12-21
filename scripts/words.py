"""What the site itself says is in data/words/<lang>.yaml, one file a language with the same keys. The chapters are in docs/ and docs/<lang>/,
the names of the steps in data/ and data/<lang>/. A language is published when it stands in LANGS; then a missing file or word stops the build."""
import pathlib
import re
import sys

import yaml

ROOT = pathlib.Path(__file__).resolve().parent.parent
LANGS = ["en", "ar", "fr", "es", "tr", "id", "ur"]
RTL = {"ar", "ur"}
REPO = "https://github.com/amado2k5/islam-museum-theory"
MUSEUM = {"en": "English", "ar": "العربية", "ur": "اردو", "fr": "Français", "es": "Español", "tr": "Türkçe", "id": "Bahasa Indonesia"}  # the museum's seven; /<lang>/ answers for each

# The front address, "/", is the English map. Someone who comes straight to it gets the language they chose here last time, or else the first of
# their browser's languages that the theory is written in. Whoever follows a link inside the site, or one that names a language, is left where it leads.
CHOOSE = """<script>(()=>{try{
const have=@@HAVE@@,q=new URLSearchParams(location.search),clean=()=>{q.delete('lang');history.replaceState(null,'',location.pathname+(q.size?'?'+q:'')+location.hash)};
if(q.has('lang'))return clean();
if(q.has('film')||document.referrer.startsWith(location.origin+'/')||performance.getEntriesByType('navigation')[0]?.type==='reload')return;
let last=null;try{last=localStorage.getItem('lang')}catch{}
const l=have.includes(last)?last:(navigator.languages||[navigator.language]).map(x=>x.slice(0,2).toLowerCase()).find(x=>have.includes(x));
if(l&&l!=='en')location.replace('/'+l+'/'+location.search+location.hash)
}catch{}})()</script>
"""
# On every page: a click on a language is remembered on this device, and nowhere else.
KEEP = """<script>addEventListener('click',e=>{const a=e.target.closest('a[data-lang]');if(a)try{localStorage.setItem('lang',a.dataset.lang)}catch{}})</script>
"""

PAGES = {"about.md": "about", "theory.md": "theory", "challenges.md": "questions", "gaps.md": "objections", "prior-work.md": "before", "method.md": "method",
         "experiments.md": "experiments", "independent-check.md": "independent-check", "data.md": "sources"}  # source file: address
NAV = ["/", "/theory/", "/steps/", "/films/", "/questions/", "/paper/", "/about/"]
FOOT = ["/before/", "/method/", "/objections/", "/experiments/", "/sources/", "/independent-check/", "/paper/", "/book/", "=/data/", REPO]


def differs(a, b, at):
    """Where a language does not match the English: the same keys and lengths, and in each string the same blanks and tags."""
    if isinstance(a, dict) and "other" in a or isinstance(b, dict) and "other" in b:  # said by number: each language has its own forms
        return []
    if isinstance(a, dict) and isinstance(b, dict):
        return [f"{at}.{k}" for k in a.keys() ^ b.keys()] + [x for k in a.keys() & b.keys() for x in differs(a[k], b[k], f"{at}.{k}")]
    if isinstance(a, list) and isinstance(b, list) and len(a) == len(b):
        return [x for k, (c, d) in enumerate(zip(a, b)) for x in differs(c, d, f"{at}.{k}")]
    marks = lambda x: sorted(re.findall(r"\{\w+\}|</?\w+", x))  # noqa: E731
    return [] if isinstance(a, str) and isinstance(b, str) and marks(a) == marks(b) else [at]


def words(lang):
    w = yaml.safe_load((ROOT / "data" / "words" / f"{lang}.yaml").read_text())
    if wrong := differs(ENGLISH, w, lang):
        sys.exit(f"data/words/{lang}.yaml does not match the English at {', '.join(wrong)}")
    w["home"] = f'<a class="home" href="https://islam.museum/{lang}/"><span aria-hidden="true">{"→" if lang in RTL else "←"}</span> <span class="long">{w["back"]}</span> islam.museum</a>'
    return w


ENGLISH = yaml.safe_load((ROOT / "data" / "words" / "en.yaml").read_text())
WORDS = {k: words(k) for k in LANGS}
