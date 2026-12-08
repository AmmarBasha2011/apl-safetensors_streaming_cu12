"""مولّد تلقائياً — مكتبة safetensors_streaming_cu12 لـ APL.

مكتبة safetensors_streaming_cu12 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية safetensors_streaming_cu12، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SAFETENSORS_STREAMING_CU12_FUNCS = {
    "سافيتينسورس_ستريمينج_كو_12_سافيتينسورس_ستريمينج_تدفق_تينسورس": "safetensors_streaming_cu12.safetensors_streaming.stream_tensors",
    "سافيتينسورس_ستريمينج_كو_12_سافيتينسورس_ستريمينج_تدفق_شارديد": "safetensors_streaming_cu12.safetensors_streaming.stream_sharded",
    "سافيتينسورس_ستريمينج_كو_12_سافيتينسورس_ستريمينج_حمّل_شارديد": "safetensors_streaming_cu12.safetensors_streaming.load_sharded",
    "سافيتينسورس_ستريمينج_كو_12_سافيتينسورس_ستريمينج_حمّل_ملف": "safetensors_streaming_cu12.safetensors_streaming.load_file",
    "سافيتينسورس_ستريمينج_كو_12_سافيتينسورس_ستريمينج_ساف_افتح": "safetensors_streaming_cu12.safetensors_streaming.safe_open",
    "سافيتينسورس_ستريمينج_كو_12_سافيتينسورس_ستريمينج_فيرسيون": "safetensors_streaming_cu12.safetensors_streaming.version",
    "سافيتينسورس_ستريمينج_كو_12_سافيتينسورس_ستريمينج_كودا_افيلابل": "safetensors_streaming_cu12.safetensors_streaming.cuda_available",
}

SAFETENSORS_STREAMING_CU12_CONSTS = {
}

IMPORT_MODULES = ['safetensors_streaming_cu12', 'safetensors_streaming_cu12.safetensors_streaming']
IMPORT_CHECK = r"(?<![\w.])(?:safetensors_streaming_cu12)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SAFETENSORS_STREAMING_CU12_HELP = [
    "# safetensors_streaming_cu12 - مكتبة safetensors_streaming_cu12 للغة APL",
]

_SAFETENSORS_STREAMING_CU12_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _safetensors_streaming_cu12_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SAFETENSORS_STREAMING_CU12_CONSTS:
        return SAFETENSORS_STREAMING_CU12_CONSTS[word]
    if word in SAFETENSORS_STREAMING_CU12_FUNCS:
        return SAFETENSORS_STREAMING_CU12_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SAFETENSORS_STREAMING_CU12_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SAFETENSORS_STREAMING_CU12_TOKEN.sub(_safetensors_streaming_cu12_replace, text)
