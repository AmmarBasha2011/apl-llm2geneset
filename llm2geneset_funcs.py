"""مولّد تلقائياً — مكتبة llm2geneset لـ APL.

مكتبة llm2geneset للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية llm2geneset، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LLM2GENESET_FUNCS = {
    "لم_2_جينيسيت_إحصاءات_فدركوريكتيون": "llm2geneset.stats.fdrcorrection",
    "لم_2_جينيسيت_إحصاءات_كالك_بفالويس": "llm2geneset.stats.calc_pvalues",
    "لم_2_جينيسيت_إحصاءات_مولتيبل_تيستينج_كوريكتيون": "llm2geneset.stats.multiple_testing_correction",
    "لم_2_جينيسيت_سكيليتون_بارس_ارجس": "llm2geneset.skeleton.parse_args",
    "لم_2_جينيسيت_سكيليتون_سيتوب_تسجيل": "llm2geneset.skeleton.setup_logging",
    "لم_2_جينيسيت_سكيليتون_شغّل": "llm2geneset.skeleton.run",
    "لم_2_جينيسيت_سكيليتون_فيب": "llm2geneset.skeleton.fib",
    "لم_2_جينيسيت_سكيليتون_مين": "llm2geneset.skeleton.main",
    "لم_2_جينيسيت_لم_2_جينيسيت_اقرأ_جمت": "llm2geneset.llm2geneset.read_gmt",
    "لم_2_جينيسيت_لم_2_جينيسيت_ب_فروم_جينيس": "llm2geneset.llm2geneset.bp_from_genes",
    "لم_2_جينيسيت_لم_2_جينيسيت_جس_بروبوسال": "llm2geneset.llm2geneset.gs_proposal",
    "لم_2_جينيسيت_لم_2_جينيسيت_جس_بروبوسال_بينتش": "llm2geneset.llm2geneset.gs_proposal_bench",
    "لم_2_جينيسيت_لم_2_جينيسيت_جس_ورا_بينتش": "llm2geneset.llm2geneset.gs_ora_bench",
    "لم_2_جينيسيت_لم_2_جينيسيت_جسي_بينتش": "llm2geneset.llm2geneset.gsai_bench",
    "لم_2_جينيسيت_لم_2_جينيسيت_جلب_جينيس": "llm2geneset.llm2geneset.get_genes",
    "لم_2_جينيسيت_لم_2_جينيسيت_جلب_جينيس_بينتش": "llm2geneset.llm2geneset.get_genes_bench",
    "لم_2_جينيسيت_لم_2_جينيسيت_جلب_يمبيدينجس": "llm2geneset.llm2geneset.get_embeddings",
    "لم_2_جينيسيت_لم_2_جينيسيت_سيل_كونف": "llm2geneset.llm2geneset.sel_conf",
    "لم_2_جينيسيت_لم_2_جينيسيت_سيمبل_ورا": "llm2geneset.llm2geneset.simple_ora",
    "لم_2_جينيسيت_لم_2_جينيسيت_صفّي_عناصر_حسب_ثريشولد": "llm2geneset.llm2geneset.filter_items_by_threshold",
    "لم_2_جينيسيت_لم_2_جينيسيت_يكستراكت_آخر_كود_بلوك": "llm2geneset.llm2geneset.extract_last_code_block",
    "لم_2_جينيسيت_لم_2_جينيسيت_ينسيمبل_جينيس": "llm2geneset.llm2geneset.ensemble_genes",
}

LLM2GENESET_CONSTS = {
}

IMPORT_MODULES = ['llm2geneset', 'llm2geneset.llm2geneset', 'llm2geneset.skeleton', 'llm2geneset.stats']
IMPORT_CHECK = r"(?<![\w.])(?:llm2geneset)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LLM2GENESET_HELP = [
    "# llm2geneset - مكتبة llm2geneset للغة APL",
]

_LLM2GENESET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _llm2geneset_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LLM2GENESET_CONSTS:
        return LLM2GENESET_CONSTS[word]
    if word in LLM2GENESET_FUNCS:
        return LLM2GENESET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LLM2GENESET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LLM2GENESET_TOKEN.sub(_llm2geneset_replace, text)
