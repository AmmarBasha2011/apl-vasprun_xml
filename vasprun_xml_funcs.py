"""مولّد تلقائياً — مكتبة vasprun_xml لـ APL.

مكتبة vasprun للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية vasprun، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VASPRUN_XML_FUNCS = {
    "فاسبرون_IR_IR": "vasprun.IR.IR",
    "فاسبرون_IR_IR_شو": "vasprun.IR.IR.show",
    "فاسبرون_IR_كومبوت_يبسيلون_حسب_موديس": "vasprun.IR.compute_epsilon_by_modes",
    "فاسبرون_سمير_بيانات": "vasprun.smear_data",
    "فاسبرون_فاسبرون": "vasprun.vasprun",
    "فاسبرون_فاسبرون_اسيجن_نوع": "vasprun.vasprun.assign_type",
    "فاسبرون_فاسبرون_بارس_اري": "vasprun.vasprun.parse_array",
    "فاسبرون_فاسبرون_بارس_اسم_اري": "vasprun.vasprun.parse_name_array",
    "فاسبرون_فاسبرون_بارس_باراميتيرس": "vasprun.vasprun.parse_parameters",
    "فاسبرون_فاسبرون_بارس_باندباث": "vasprun.vasprun.parse_bandpath",
    "فاسبرون_فاسبرون_بارس_بروجيكتيد": "vasprun.vasprun.parse_projected",
    "فاسبرون_فاسبرون_بارس_بورن_تشج": "vasprun.vasprun.parse_born_chg",
    "فاسبرون_فاسبرون_بارس_دوس": "vasprun.vasprun.parse_dos",
    "فاسبرون_فاسبرون_بارس_دينمات": "vasprun.vasprun.parse_dynmat",
    "فاسبرون_فاسبرون_بارس_ف": "vasprun.vasprun.parse_v",
    "فاسبرون_فاسبرون_بارس_فاري": "vasprun.vasprun.parse_varray",
    "فاسبرون_فاسبرون_بارس_فاري_بيماتجين": "vasprun.vasprun.parse_varray_pymatgen",
    "فاسبرون_فاسبرون_بارس_فاسبكسمل": "vasprun.vasprun.parse_vaspxml",
    "فاسبرون_فاسبرون_بارس_فينالبوس": "vasprun.vasprun.parse_finalpos",
    "فاسبرون_فاسبرون_بارس_كالكولاتيون": "vasprun.vasprun.parse_calculation",
    "فاسبرون_فاسبرون_بارس_كبوينتس": "vasprun.vasprun.parse_kpoints",
    "فاسبرون_فاسبرون_بارس_كومبوسيتيون": "vasprun.vasprun.parse_composition",
    "فاسبرون_فاسبرون_بارس_ي_تاج_كوليكتيون": "vasprun.vasprun.parse_i_tag_collection",
    "فاسبرون_فاسبرون_بارس_يجينفالوي": "vasprun.vasprun.parse_eigenvalue",
    "فاسبرون_فاسبرون_بلوت_باند": "vasprun.vasprun.plot_band",
    "فاسبرون_فاسبرون_بلوت_دوس": "vasprun.vasprun.plot_dos",
    "فاسبرون_فاسبرون_جلب_باند_جاب": "vasprun.vasprun.get_band_gap",
    "فاسبرون_فاسبرون_جلب_باندس": "vasprun.vasprun.get_bands",
    "فاسبرون_فاسبرون_جلب_بوتكار": "vasprun.vasprun.get_potcar",
    "فاسبرون_فاسبرون_جلب_دوس": "vasprun.vasprun.get_dos",
    "فاسبرون_فاسبرون_جلب_فبم": "vasprun.vasprun.get_vbm",
    "فاسبرون_فاسبرون_جلب_فورمولا": "vasprun.vasprun.get_formula",
    "فاسبرون_فاسبرون_جلب_كبم": "vasprun.vasprun.get_cbm",
    "فاسبرون_فاسبرون_جلب_يليمينت": "vasprun.vasprun.get_element",
    "فاسبرون_فاسبرون_شو_يجينفالويس_حسب_باند": "vasprun.vasprun.show_eigenvalues_by_band",
    "فاسبرون_فاسبرون_قاموس_كلين": "vasprun.vasprun.dict_clean",
    "فاسبرون_فاسبرون_يجينفالويس_حسب_باند": "vasprun.vasprun.eigenvalues_by_band",
    "فاسبرون_فاسبرون_يكسبورت_بوسكار": "vasprun.vasprun.export_poscar",
    "فاسبرون_فاسبرون_يكسبورت_كبوينتس": "vasprun.vasprun.export_kpoints",
    "فاسبرون_فاسبرون_يكسبورت_ينكار": "vasprun.vasprun.export_incar",
    "فاسبرون_ونيتس": "vasprun.units",
}

VASPRUN_XML_CONSTS = {
}

IMPORT_MODULES = ['vasprun', 'vasprun.IR']
IMPORT_CHECK = r"(?<![\w.])(?:vasprun)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VASPRUN_XML_HELP = [
    "# vasprun_xml - مكتبة vasprun للغة APL",
]

_VASPRUN_XML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _vasprun_xml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VASPRUN_XML_CONSTS:
        return VASPRUN_XML_CONSTS[word]
    if word in VASPRUN_XML_FUNCS:
        return VASPRUN_XML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VASPRUN_XML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VASPRUN_XML_TOKEN.sub(_vasprun_xml_replace, text)
