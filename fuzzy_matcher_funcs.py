"""مولّد تلقائياً — مكتبة fuzzy_matcher لـ APL.

مكتبة fuzzy_matcher للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fuzzy_matcher، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FUZZY_MATCHER_FUNCS = {
    "فازي_ماتشر_بروسيس_بارتيال_ديستانك": "fuzzy_matcher.process.partial_distance",
    "فازي_ماتشر_بروسيس_بارتيال_راتيو": "fuzzy_matcher.process.partial_ratio",
    "فازي_ماتشر_بروسيس_ديستانك": "fuzzy_matcher.process.distance",
    "فازي_ماتشر_بروسيس_راتيو": "fuzzy_matcher.process.ratio",
    "فازي_ماتشر_بروسيس_يكستراكت": "fuzzy_matcher.process.extract",
}

FUZZY_MATCHER_CONSTS = {
}

IMPORT_MODULES = ['fuzzy_matcher', 'fuzzy_matcher.process']
IMPORT_CHECK = r"(?<![\w.])(?:fuzzy_matcher)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FUZZY_MATCHER_HELP = [
    "# fuzzy_matcher - مكتبة fuzzy_matcher للغة APL",
]

_FUZZY_MATCHER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fuzzy_matcher_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FUZZY_MATCHER_CONSTS:
        return FUZZY_MATCHER_CONSTS[word]
    if word in FUZZY_MATCHER_FUNCS:
        return FUZZY_MATCHER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FUZZY_MATCHER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FUZZY_MATCHER_TOKEN.sub(_fuzzy_matcher_replace, text)
