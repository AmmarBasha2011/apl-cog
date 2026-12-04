"""مولّد تلقائياً — مكتبة cog لـ APL.

مكتبة cog للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cog، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

COG_FUNCS = {
    "كوج_أنواع_URL_مسار": "cog.types.URLPath",
    "كوج_أنواع_URL_مسار_كونفيرت": "cog.types.URLPath.convert",
    "كوج_أنواع_URL_مسار_ونلينك": "cog.types.URLPath.unlink",
    "كوج_أنواع_URL_ملف": "cog.types.URLFile",
    "كوج_أنواع_اسينك_كونكاتينات_مكرر": "cog.types.AsyncConcatenateIterator",
    "كوج_أنواع_جلب_فيلينام": "cog.types.get_filename",
    "كوج_أنواع_سيكريت": "cog.types.Secret",
    "كوج_أنواع_سيكريت_جلب_سيكريت_قيمة": "cog.types.Secret.get_secret_value",
    "كوج_أنواع_كونكاتينات_مكرر": "cog.types.ConcatenateIterator",
    "كوج_أنواع_مسار": "cog.types.Path",
    "كوج_أنواع_مسار_فاليدات": "cog.types.Path.validate",
    "كوج_أنواع_ملف": "cog.types.File",
    "كوج_أنواع_ملف_فاليدات": "cog.types.File.validate",
    "كوج_بريديكتور_أساس_بريديكتور": "cog.predictor.BasePredictor",
    "كوج_بريديكتور_أساس_رونير": "cog.predictor.BaseRunner",
    "كوج_بريديكتور_أساس_رونير_بريديكت": "cog.predictor.BaseRunner.predict",
    "كوج_بريديكتور_أساس_رونير_ريكورد_متري": "cog.predictor.BaseRunner.record_metric",
    "كوج_بريديكتور_أساس_رونير_سيتوب": "cog.predictor.BaseRunner.setup",
    "كوج_بريديكتور_أساس_رونير_شغّل": "cog.predictor.BaseRunner.run",
    "كوج_بريديكتور_حمّل_بريديكتور_فروم_ريف": "cog.predictor.load_predictor_from_ref",
    "كوج_بريديكتور_يكستراكت_سيتوب_ويغتس": "cog.predictor.extract_setup_weights",
    "كوج_بريديكتور_يملك_سيتوب_ويغتس": "cog.predictor.has_setup_weights",
    "كوج_ستريمينج": "cog.streaming",
    "كوج_سوبريس_اوتبوت_سوبريس_اوتبوت": "cog.suppress_output.suppress_output",
    "كوج_سيرفير_هتب_نمط": "cog.server.http.Mode",
    "كوج_كودير_كودير": "cog.coder.Coder",
    "كوج_كودير_كودير_ديكود": "cog.coder.Coder.decode",
    "كوج_كودير_كودير_ريجيستير": "cog.coder.Coder.register",
    "كوج_كودير_كودير_فاكتوري": "cog.coder.Coder.factory",
    "كوج_كودير_كودير_لوكوب": "cog.coder.Coder.lookup",
    "كوج_كودير_كودير_ينكود": "cog.coder.Coder.encode",
    "كوج_كورينت_سكوب": "cog.current_scope",
    "كوج_كونكورينت": "cog.concurrent",
    "كوج_موديل_أساس_موديل": "cog.model.BaseModel",
    "كوج_نمط_نمط": "cog.mode.Mode",
    "كوج_يرورس_إعداد_دويس_نوت_يكسيست": "cog.errors.ConfigDoesNotExist",
    "كوج_يرورس_بريديكتور_نوت_ضبط": "cog.errors.PredictorNotSet",
    "كوج_يرورس_كوج_خطأ": "cog.errors.CogError",
    "كوج_ينبوت_فيلد_معلومات": "cog.input.FieldInfo",
    "كوج_ينبوت_ينبوت": "cog.input.Input",
}

COG_CONSTS = {
    "كوج_أنواع_فيلينام_MAX_طول": "cog.types.FILENAME_MAX_LENGTH",
}

IMPORT_MODULES = ['cog', 'cog.coder', 'cog.errors', 'cog.input', 'cog.mode', 'cog.model', 'cog.predictor', 'cog.server.http', 'cog.suppress_output', 'cog.types']
IMPORT_CHECK = r"(?<![\w.])(?:cog)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

COG_HELP = [
    "# cog - مكتبة cog للغة APL",
]

_COG_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cog_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in COG_CONSTS:
        return COG_CONSTS[word]
    if word in COG_FUNCS:
        return COG_FUNCS[word] + (open_paren or "")
    return match.group(0)


def COG_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _COG_TOKEN.sub(_cog_replace, text)
