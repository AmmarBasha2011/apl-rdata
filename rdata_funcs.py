"""مولّد تلقائياً — مكتبة rdata لـ APL.

مكتبة rdata للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية rdata، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

RDATA_FUNCS = {
    "رداتا_كونفيرسيون_إلى_ر_بويلد_ر_حرف": "rdata.conversion.to_r.build_r_char",
    "رداتا_كونفيرسيون_إلى_ر_بويلد_ر_قائمة": "rdata.conversion.to_r.build_r_list",
    "رداتا_كونفيرسيون_إلى_ر_بويلد_ر_وبجيكت": "rdata.conversion.to_r.build_r_object",
    "رداتا_كونفيرسيون_إلى_ر_داتافرام_كونستروكتور": "rdata.conversion.to_r.dataframe_constructor",
    "رداتا_كونفيرسيون_إلى_ر_رانجينديكس_كونستروكتور": "rdata.conversion.to_r.rangeindex_constructor",
    "رداتا_كونفيرسيون_إلى_ر_كاتيجوريكال_كونستروكتور": "rdata.conversion.to_r.categorical_constructor",
    "رداتا_كونفيرسيون_إلى_ر_كونفيرت_بد_اري_إلى_نب_اري": "rdata.conversion.to_r.convert_pd_array_to_np_array",
    "رداتا_كونفيرسيون_إلى_ر_كونفيرت_بيثون_إلى_ر_بيانات": "rdata.conversion.to_r.convert_python_to_r_data",
    "رداتا_كونفيرسيون_إلى_ر_كونفيرت_بيثون_إلى_ر_وبجيكت": "rdata.conversion.to_r.convert_python_to_r_object",
    "رداتا_كونفيرسيون_إلى_ر_كونفيرتير_فروم_بيثون_إلى_R": "rdata.conversion.to_r.ConverterFromPythonToR",
    "رداتا_كونفيرسيون_إلى_ر_كونفيرتير_فروم_بيثون_إلى_R_كونفيرت_إلى_ر_اتريبوتيس": "rdata.conversion.to_r.ConverterFromPythonToR.convert_to_r_attributes",
    "رداتا_كونفيرسيون_إلى_ر_كونفيرتير_فروم_بيثون_إلى_R_كونفيرت_إلى_ر_بيانات": "rdata.conversion.to_r.ConverterFromPythonToR.convert_to_r_data",
    "رداتا_كونفيرسيون_إلى_ر_كونفيرتير_فروم_بيثون_إلى_R_كونفيرت_إلى_ر_سيم": "rdata.conversion.to_r.ConverterFromPythonToR.convert_to_r_sym",
    "رداتا_كونفيرسيون_إلى_ر_كونفيرتير_فروم_بيثون_إلى_R_كونفيرت_إلى_ر_وبجيكت": "rdata.conversion.to_r.ConverterFromPythonToR.convert_to_r_object",
    "رداتا_ميسينج_جلب_نا_قيمة": "rdata.missing.get_na_value",
    "رداتا_ميسينج_ماسك_نا_قيم": "rdata.missing.mask_na_values",
    "رداتا_ميسينج_هل_نا": "rdata.missing.is_na",
    "رداتا_ونبارسير_ونبارس_بيانات": "rdata.unparser.unparse_data",
    "رداتا_ونبارسير_ونبارس_فيليوبج": "rdata.unparser.unparse_fileobj",
    "رداتا_ونبارسير_ونبارس_ملف": "rdata.unparser.unparse_file",
}

RDATA_CONSTS = {
    "رداتا_TYPE_تشيكينج": "rdata.TYPE_CHECKING",
    "رداتا_كونفيرسيون_إلى_ر_R_FLOAT_NA": "rdata.conversion.to_r.R_FLOAT_NA",
    "رداتا_كونفيرسيون_إلى_ر_R_مينيموم_فيرسيون_WITH_التريب": "rdata.conversion.to_r.R_MINIMUM_VERSION_WITH_ALTREP",
    "رداتا_كونفيرسيون_إلى_ر_R_مينيموم_فيرسيون_WITH_ينكودينج": "rdata.conversion.to_r.R_MINIMUM_VERSION_WITH_ENCODING",
    "رداتا_كونفيرسيون_إلى_ر_TYPE_تشيكينج": "rdata.conversion.to_r.TYPE_CHECKING",
    "رداتا_كونفيرسيون_إلى_ر_افتراضي_R_فيرسيون_سيرياليزيد": "rdata.conversion.to_r.DEFAULT_R_VERSION_SERIALIZED",
    "رداتا_كونفيرسيون_إلى_ر_افتراضي_فورمات_فيرسيون": "rdata.conversion.to_r.DEFAULT_FORMAT_VERSION",
    "رداتا_ميسينج_R_FLOAT_NA": "rdata.missing.R_FLOAT_NA",
    "رداتا_ميسينج_TYPE_تشيكينج": "rdata.missing.TYPE_CHECKING",
    "رداتا_ونبارسير_TYPE_تشيكينج": "rdata.unparser.TYPE_CHECKING",
}

IMPORT_MODULES = ['rdata', 'rdata.conversion.to_r', 'rdata.missing', 'rdata.unparser']
IMPORT_CHECK = r"(?<![\w.])(?:rdata)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

RDATA_HELP = [
    "# rdata - مكتبة rdata للغة APL",
]

_RDATA_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _rdata_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in RDATA_CONSTS:
        return RDATA_CONSTS[word]
    if word in RDATA_FUNCS:
        return RDATA_FUNCS[word] + (open_paren or "")
    return match.group(0)


def RDATA_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _RDATA_TOKEN.sub(_rdata_replace, text)
