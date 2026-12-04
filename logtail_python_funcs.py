"""مولّد تلقائياً — مكتبة logtail_python لـ APL.

مكتبة logtail للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية logtail، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LOGTAIL_PYTHON_FUNCS = {
    "لوجتيل_رق_وركير": "logtail.rq.Worker",
    "لوجتيل_رق_وركير_بيرفورم_جوب": "logtail.rq.Worker.perform_job",
    "لوجتيل_فرام_إنشاء_فرام": "logtail.frame.create_frame",
    "لوجتيل_فلوشير_ترانسبورت_فرام": "logtail.flusher.TransportFrame",
    "لوجتيل_فلوشير_فلوش_وركير": "logtail.flusher.FlushWorker",
    "لوجتيل_فلوشير_فلوش_وركير_ستيب": "logtail.flusher.FlushWorker.step",
    "لوجتيل_فلوشير_فلوش_وركير_شغّل": "logtail.flusher.FlushWorker.run",
    "لوجتيل_فلوشير_فلوش_وركير_فلوش": "logtail.flusher.FlushWorker.flush",
    "لوجتيل_فلوشير_ين_فلوش_وركير": "logtail.flusher.in_flush_worker",
    "لوجتيل_فورماتير_لوجتيل_فورماتير": "logtail.formatter.LogtailFormatter",
    "لوجتيل_فورماتير_لوجتيل_فورماتير_فورمات": "logtail.formatter.LogtailFormatter.format",
    "لوجتيل_هاندلير_لوجتيل_هاندلير": "logtail.handler.LogtailHandler",
    "لوجتيل_هاندلير_لوجتيل_هاندلير_فلوش": "logtail.handler.LogtailHandler.flush",
    "لوجتيل_هاندلير_لوجتيل_هاندلير_يميت": "logtail.handler.LogtailHandler.emit",
    "لوجتيل_هاندلير_لوجتيل_هاندلير_ينسور_فلوش_ثريد_اليف": "logtail.handler.LogtailHandler.ensure_flush_thread_alive",
    "لوجتيل_هيلبيرس_لوجتيل_كونتيكست": "logtail.helpers.LogtailContext",
    "لوجتيل_هيلبيرس_لوجتيل_كونتيكست_اطوِ": "logtail.helpers.LogtailContext.collapse",
    "لوجتيل_هيلبيرس_لوجتيل_كونتيكست_كونتيكست": "logtail.helpers.LogtailContext.context",
    "لوجتيل_هيلبيرس_لوجتيل_كونتيكست_يكسيستس": "logtail.helpers.LogtailContext.exists",
    "لوجتيل_وبلودير_فاك_500": "logtail.uploader.Fake500",
    "لوجتيل_وبلودير_وبلودير": "logtail.uploader.Uploader",
    "لوجتيل_وبلودير_وبلودير_ريسيت": "logtail.uploader.Uploader.reset",
}

LOGTAIL_PYTHON_CONSTS = {
    "لوجتيل_هاندلير_افتراضي_CHECK_ينتيرفال": "logtail.handler.DEFAULT_CHECK_INTERVAL",
    "لوجتيل_هاندلير_افتراضي_DROP_EXTRA_يفينتس": "logtail.handler.DEFAULT_DROP_EXTRA_EVENTS",
    "لوجتيل_هاندلير_افتراضي_FLUSH_مهلة": "logtail.handler.DEFAULT_FLUSH_TIMEOUT",
    "لوجتيل_هاندلير_افتراضي_FLUSH_ينتيرفال": "logtail.handler.DEFAULT_FLUSH_INTERVAL",
    "لوجتيل_هاندلير_افتراضي_HOST": "logtail.handler.DEFAULT_HOST",
    "لوجتيل_هاندلير_افتراضي_RAISE_يكسيبتيونس": "logtail.handler.DEFAULT_RAISE_EXCEPTIONS",
    "لوجتيل_هاندلير_افتراضي_بوفير_كاباسيتي": "logtail.handler.DEFAULT_BUFFER_CAPACITY",
    "لوجتيل_هاندلير_افتراضي_تضمين_EXTRA_اتريبوتيس": "logtail.handler.DEFAULT_INCLUDE_EXTRA_ATTRIBUTES",
    "لوجتيل_هاندلير_افتراضي_مهلة": "logtail.handler.DEFAULT_TIMEOUT",
}

IMPORT_MODULES = ['logtail', 'logtail.flusher', 'logtail.formatter', 'logtail.frame', 'logtail.handler', 'logtail.helpers', 'logtail.rq', 'logtail.uploader']
IMPORT_CHECK = r"(?<![\w.])(?:logtail)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LOGTAIL_PYTHON_HELP = [
    "# logtail_python - مكتبة logtail للغة APL",
]

_LOGTAIL_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _logtail_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LOGTAIL_PYTHON_CONSTS:
        return LOGTAIL_PYTHON_CONSTS[word]
    if word in LOGTAIL_PYTHON_FUNCS:
        return LOGTAIL_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LOGTAIL_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LOGTAIL_PYTHON_TOKEN.sub(_logtail_python_replace, text)
