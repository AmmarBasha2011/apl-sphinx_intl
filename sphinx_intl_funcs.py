"""مولّد تلقائياً — مكتبة sphinx_intl لـ APL.

مكتبة sphinx_intl للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية sphinx_intl، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPHINX_INTL_FUNCS = {
    "مكتبة_باسيك_بويلد": "sphinx_intl.basic.build",
    "مكتبة_باسيك_جلب_لانج_ديرس": "sphinx_intl.basic.get_lang_dirs",
    "مكتبة_باسيك_حالة": "sphinx_intl.basic.stat",
    "مكتبة_باسيك_حدّث": "sphinx_intl.basic.update",
    "مكتبة_باسيك_حدّث_عنصر": "sphinx_intl.basic.UpdateItem",
    "مكتبة_باسيك_حدّث_نتيجة": "sphinx_intl.basic.UpdateResult",
    "مكتبة_بيكومبات_ريلباث": "sphinx_intl.pycompat.relpath",
    "مكتبة_بيكومبات_كونفيرت_ويث_2_إلى_3": "sphinx_intl.pycompat.convert_with_2to3",
    "مكتبة_بيكومبات_يكسيكفيل": "sphinx_intl.pycompat.execfile_",
    "مكتبة_ترانسيفيكس_إنشاء_ترانسيفيكسرك": "sphinx_intl.transifex.create_transifexrc",
    "مكتبة_ترانسيفيكس_إنشاء_تكسكونفيج": "sphinx_intl.transifex.create_txconfig",
    "مكتبة_ترانسيفيكس_تشيك_ترانسيفيكس_كلي_ينستاليد": "sphinx_intl.transifex.check_transifex_cli_installed",
    "مكتبة_ترانسيفيكس_حدّث_تكسكونفيج_ريساورسيس": "sphinx_intl.transifex.update_txconfig_resources",
    "مكتبة_ترانسيفيكس_نورماليز_ريساورك_اسم": "sphinx_intl.transifex.normalize_resource_name",
    "مكتبة_سفينكس_وتيل_تاجس": "sphinx_intl.sphinx_util.Tags",
    "مكتبة_سفينكس_وتيل_تاجس_أضف": "sphinx_intl.sphinx_util.Tags.add",
    "مكتبة_سفينكس_وتيل_تاجس_احذف": "sphinx_intl.sphinx_util.Tags.remove",
    "مكتبة_سفينكس_وتيل_تاجس_يملك": "sphinx_intl.sphinx_util.Tags.has",
    "مكتبة_كاتالوج_اكتب_مو": "sphinx_intl.catalog.write_mo",
    "مكتبة_كاتالوج_ترانسلاتيد_ينتريس": "sphinx_intl.catalog.translated_entries",
    "مكتبة_كاتالوج_حدّث_ويث_فوزي": "sphinx_intl.catalog.update_with_fuzzy",
    "مكتبة_كاتالوج_حمّل_بو": "sphinx_intl.catalog.load_po",
    "مكتبة_كاتالوج_فرّغ_بو": "sphinx_intl.catalog.dump_po",
    "مكتبة_كاتالوج_فوزي_ينتريس": "sphinx_intl.catalog.fuzzy_entries",
    "مكتبة_كاتالوج_ونترانسلاتيد_ينتريس": "sphinx_intl.catalog.untranslated_entries",
    "مكتبة_كوماندس_اقرأ_إعداد": "sphinx_intl.commands.read_config",
    "مكتبة_كوماندس_تاجس_نوع": "sphinx_intl.commands.TagsType",
    "مكتبة_كوماندس_تاجس_نوع_كونفيرت": "sphinx_intl.commands.TagsType.convert",
    "مكتبة_كوماندس_جلب_لانج_ديرس": "sphinx_intl.commands.get_lang_dirs",
    "مكتبة_كوماندس_لانجواجيس_نوع": "sphinx_intl.commands.LanguagesType",
    "مكتبة_كوماندس_لانجواجيس_نوع_كونفيرت": "sphinx_intl.commands.LanguagesType.convert",
}

SPHINX_INTL_CONSTS = {
    "مكتبة_ترانسيفيكس_ترانسيفيكسرك_تيمبلات": "sphinx_intl.transifex.TRANSIFEXRC_TEMPLATE",
    "مكتبة_ترانسيفيكس_تكسكونفيج_تيمبلات": "sphinx_intl.transifex.TXCONFIG_TEMPLATE",
    "مكتبة_كوماندس_ينفار_بريفيكس": "sphinx_intl.commands.ENVVAR_PREFIX",
}

IMPORT_MODULES = ['sphinx_intl', 'sphinx_intl.basic', 'sphinx_intl.catalog', 'sphinx_intl.commands', 'sphinx_intl.pycompat', 'sphinx_intl.sphinx_util', 'sphinx_intl.transifex']
IMPORT_CHECK = r"(?<![\w.])(?:sphinx_intl)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPHINX_INTL_HELP = [
    "# sphinx_intl - مكتبة sphinx_intl للغة APL",
]

_SPHINX_INTL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _sphinx_intl_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPHINX_INTL_CONSTS:
        return SPHINX_INTL_CONSTS[word]
    if word in SPHINX_INTL_FUNCS:
        return SPHINX_INTL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPHINX_INTL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPHINX_INTL_TOKEN.sub(_sphinx_intl_replace, text)
