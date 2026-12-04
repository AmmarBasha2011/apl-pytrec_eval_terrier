"""مولّد تلقائياً — مكتبة pytrec_eval_terrier لـ APL.

مكتبة pytrec_eval للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytrec_eval، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTREC_EVAL_TERRIER_FUNCS = {
    "بيتريك_يفال_بارس_شغّل": "pytrec_eval.parse_run",
    "بيتريك_يفال_بارس_قريل": "pytrec_eval.parse_qrel",
    "بيتريك_يفال_ريليفانك_يفالواتور": "pytrec_eval.RelevanceEvaluator",
    "بيتريك_يفال_ريليفانك_يفالواتور_يفالوات": "pytrec_eval.RelevanceEvaluator.evaluate",
    "بيتريك_يفال_كومبوت_اجريجاتيد_ميسور": "pytrec_eval.compute_aggregated_measure",
}

PYTREC_EVAL_TERRIER_CONSTS = {
}

IMPORT_MODULES = ['pytrec_eval']
IMPORT_CHECK = r"(?<![\w.])(?:pytrec_eval)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTREC_EVAL_TERRIER_HELP = [
    "# pytrec_eval_terrier - مكتبة pytrec_eval للغة APL",
]

_PYTREC_EVAL_TERRIER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytrec_eval_terrier_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTREC_EVAL_TERRIER_CONSTS:
        return PYTREC_EVAL_TERRIER_CONSTS[word]
    if word in PYTREC_EVAL_TERRIER_FUNCS:
        return PYTREC_EVAL_TERRIER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTREC_EVAL_TERRIER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTREC_EVAL_TERRIER_TOKEN.sub(_pytrec_eval_terrier_replace, text)
