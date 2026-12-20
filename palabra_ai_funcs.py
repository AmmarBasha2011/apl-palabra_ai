"""مولّد تلقائياً — مكتبة palabra_ai لـ APL.

مكتبة palabra_ai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية palabra_ai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PALABRA_AI_FUNCS = {
    "بالابرا_أي_آي_اوديو_اقرأ_واف": "palabra_ai.audio.read_wav",
    "بالابرا_أي_آي_اوديو_اكتب_واف": "palabra_ai.audio.write_wav",
    "بالابرا_أي_آي_اوديو_باسيد_تشونكس": "palabra_ai.audio.paced_chunks",
    "بالابرا_أي_آي_اوديو_تشونكس": "palabra_ai.audio.chunks",
    "بالابرا_أي_آي_اوديو_حمّل_بكم": "palabra_ai.audio.load_pcm",
    "بالابرا_أي_آي_تاسك_بويلد_تاسك": "palabra_ai.task.build_task",
    "بالابرا_أي_آي_تاسك_تشيك_فرق_2_تاسك": "palabra_ai.task.check_delta2_task",
    "بالابرا_أي_آي_تس_تس_سيسيون": "palabra_ai.tts.TtsSession",
    "بالابرا_أي_آي_تس_تس_سيسيون_أغلق": "palabra_ai.tts.TtsSession.close",
    "بالابرا_أي_آي_تس_تس_سيسيون_ريسيف": "palabra_ai.tts.TtsSession.receive",
    "بالابرا_أي_آي_تس_تس_سيسيون_سينثيسيز": "palabra_ai.tts.TtsSession.synthesize",
    "بالابرا_أي_آي_تس_تس_سيسيون_سيند_نص": "palabra_ai.tts.TtsSession.send_text",
    "بالابرا_أي_آي_تس_تس_سيسيون_كانسيل": "palabra_ai.tts.TtsSession.cancel",
    "بالابرا_أي_آي_تس_تس_مقطع": "palabra_ai.tts.TtsChunk",
    "بالابرا_أي_آي_ست_ست_ترانسكريبت": "palabra_ai.stt.SttTranscript",
    "بالابرا_أي_آي_ست_ست_سيسيون": "palabra_ai.stt.SttSession",
    "بالابرا_أي_آي_ست_ست_سيسيون_أغلق": "palabra_ai.stt.SttSession.close",
    "بالابرا_أي_آي_ست_ست_سيسيون_ريسيف": "palabra_ai.stt.SttSession.receive",
    "بالابرا_أي_آي_ست_ست_سيسيون_سيند_اوديو": "palabra_ai.stt.SttSession.send_audio",
    "بالابرا_أي_آي_ست_ست_سيسيون_سيند_بكم": "palabra_ai.stt.SttSession.send_pcm",
    "بالابرا_أي_آي_ست_ست_سيسيون_سيند_ملف": "palabra_ai.stt.SttSession.send_file",
    "بالابرا_أي_آي_كلينت_بالابرا": "palabra_ai.client.Palabra",
    "بالابرا_أي_آي_كلينت_بالابرا_اترانسلات_ملف": "palabra_ai.client.Palabra.atranslate_file",
    "بالابرا_أي_آي_كلينت_بالابرا_ترانسلات_ملف": "palabra_ai.client.Palabra.translate_file",
    "بالابرا_أي_آي_كلينت_بالابرا_ترجمة": "palabra_ai.client.Palabra.translation",
    "بالابرا_أي_آي_كلينت_بالابرا_تس": "palabra_ai.client.Palabra.tts",
    "بالابرا_أي_آي_كلينت_بالابرا_ست": "palabra_ai.client.Palabra.stt",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون": "palabra_ai.client.TranslationSession",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_أغلق": "palabra_ai.client.TranslationSession.close",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_باوس": "palabra_ai.client.TranslationSession.pause",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_جلب_تاسك": "palabra_ai.client.TranslationSession.get_task",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_ريس_عند_خطأ": "palabra_ai.client.TranslationSession.raise_on_error",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_ريسوم": "palabra_ai.client.TranslationSession.resume",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_ريسيف": "palabra_ai.client.TranslationSession.receive",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_سبيك": "palabra_ai.client.TranslationSession.speak",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_سيند_اوديو": "palabra_ai.client.TranslationSession.send_audio",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_سيند_بكم": "palabra_ai.client.TranslationSession.send_pcm",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_سيند_ملف": "palabra_ai.client.TranslationSession.send_file",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_ضبط_تاسك": "palabra_ai.client.TranslationSession.set_task",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_نهاية": "palabra_ai.client.TranslationSession.end",
    "بالابرا_أي_آي_كلينت_ترجمة_سيسيون_ينتيروبت": "palabra_ai.client.TranslationSession.interrupt",
    "بالابرا_أي_آي_كلينت_ريجيون": "palabra_ai.client.Region",
    "بالابرا_أي_آي_ماناجيمينت_اقرأ_عينة": "palabra_ai.management.read_sample",
    "بالابرا_أي_آي_ماناجيمينت_بروبليمس": "palabra_ai.management.problems",
    "بالابرا_أي_آي_ماناجيمينت_تشيك": "palabra_ai.management.check",
    "بالابرا_أي_آي_ماناجيمينت_جلوساري": "palabra_ai.management.Glossary",
    "بالابرا_أي_آي_ماناجيمينت_جلوساري_فروم_ابي": "palabra_ai.management.Glossary.from_api",
    "بالابرا_أي_آي_ماناجيمينت_جلوساريس_API": "palabra_ai.management.GlossariesAPI",
    "بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_إنشاء": "palabra_ai.management.GlossariesAPI.create",
    "بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_احذف": "palabra_ai.management.GlossariesAPI.delete",
    "بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_جلب": "palabra_ai.management.GlossariesAPI.get",
    "بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_حدّث": "palabra_ai.management.GlossariesAPI.update",
    "بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_دونلود": "palabra_ai.management.GlossariesAPI.download",
    "بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_قائمة": "palabra_ai.management.GlossariesAPI.list",
    "بالابرا_أي_آي_ماناجيمينت_فويسيس_API": "palabra_ai.management.VoicesAPI",
    "بالابرا_أي_آي_ماناجيمينت_فويسيس_API_إنشاء": "palabra_ai.management.VoicesAPI.create",
    "بالابرا_أي_آي_ماناجيمينت_فويسيس_API_احذف": "palabra_ai.management.VoicesAPI.delete",
    "بالابرا_أي_آي_ماناجيمينت_فويسيس_API_انتظار_ريدي": "palabra_ai.management.VoicesAPI.wait_ready",
    "بالابرا_أي_آي_ماناجيمينت_فويسيس_API_بويلتين": "palabra_ai.management.VoicesAPI.builtin",
    "بالابرا_أي_آي_ماناجيمينت_فويسيس_API_جلب": "palabra_ai.management.VoicesAPI.get",
    "بالابرا_أي_آي_ماناجيمينت_فويسيس_API_حدّث": "palabra_ai.management.VoicesAPI.update",
    "بالابرا_أي_آي_ماناجيمينت_فويسيس_API_قائمة": "palabra_ai.management.VoicesAPI.list",
    "بالابرا_أي_آي_ماناجيمينت_فويك": "palabra_ai.management.Voice",
    "بالابرا_أي_آي_ماناجيمينت_فويك_فروم_ابي": "palabra_ai.management.Voice.from_api",
    "بالابرا_أي_آي_ماناجيمينت_ماناجيمينت_API": "palabra_ai.management.ManagementAPI",
    "بالابرا_أي_آي_ماناجيمينت_ماناجيمينت_API_باجيس": "palabra_ai.management.ManagementAPI.pages",
    "بالابرا_أي_آي_ماناجيمينت_ماناجيمينت_API_ريكويست": "palabra_ai.management.ManagementAPI.request",
    "بالابرا_أي_آي_ماناجيمينت_ينتريس_إلى_كسف": "palabra_ai.management.entries_to_csv",
    "بالابرا_أي_آي_يفينتس_اوديو": "palabra_ai.events.Audio",
    "بالابرا_أي_آي_يفينتس_بارس_يفينت": "palabra_ai.events.parse_event",
    "بالابرا_أي_آي_يفينتس_تاسك_ستاتوس": "palabra_ai.events.TaskStatus",
    "بالابرا_أي_آي_يفينتس_تاسك_معلومات": "palabra_ai.events.TaskInfo",
    "بالابرا_أي_آي_يفينتس_تدفق_نهاية": "palabra_ai.events.StreamEnd",
    "بالابرا_أي_آي_يفينتس_ترانسكريبت": "palabra_ai.events.Transcript",
    "بالابرا_أي_آي_يفينتس_راو": "palabra_ai.events.Raw",
    "بالابرا_أي_آي_يفينتس_سيرفير_خطأ": "palabra_ai.events.ServerError",
    "بالابرا_أي_آي_يفينتس_سيرفير_وارنينج": "palabra_ai.events.ServerWarning",
    "بالابرا_أي_آي_يفينتس_يفينت": "palabra_ai.events.Event",
    "بالابرا_أي_آي_يكسك_ابي_خطأ": "palabra_ai.exc.ApiError",
    "بالابرا_أي_آي_يكسك_اوث_خطأ": "palabra_ai.exc.AuthError",
    "بالابرا_أي_آي_يكسك_بالابرا_خطأ": "palabra_ai.exc.PalabraError",
    "بالابرا_أي_آي_يكسك_تاسك_خطأ": "palabra_ai.exc.TaskError",
    "بالابرا_أي_آي_يكسك_سيسيون_خطأ": "palabra_ai.exc.SessionError",
    "بالابرا_أي_آي_يكسك_نوت_ريدي_خطأ": "palabra_ai.exc.NotReadyError",
}

PALABRA_AI_CONSTS = {
    "بالابرا_أي_آي_CHUNK_MS": "palabra_ai.CHUNK_MS",
    "بالابرا_أي_آي_اوتبوت_عينة_RATE": "palabra_ai.OUTPUT_SAMPLE_RATE",
    "بالابرا_أي_آي_اوديو_CHUNK_MS": "palabra_ai.audio.CHUNK_MS",
    "بالابرا_أي_آي_اوديو_اوتبوت_عينة_RATE": "palabra_ai.audio.OUTPUT_SAMPLE_RATE",
    "بالابرا_أي_آي_تاسك_ديلتا2_MODEL": "palabra_ai.task.DELTA2_MODEL",
    "بالابرا_أي_آي_تس_MAX_TEXT_LEN": "palabra_ai.tts.MAX_TEXT_LEN",
    "بالابرا_أي_آي_ست_افتراضي_عينة_RATE": "palabra_ai.stt.DEFAULT_SAMPLE_RATE",
    "بالابرا_أي_آي_كلينت_READY_مهلة": "palabra_ai.client.READY_TIMEOUT",
    "بالابرا_أي_آي_كلينت_TYPE_تشيكينج": "palabra_ai.client.TYPE_CHECKING",
    "بالابرا_أي_آي_كلينت_افتراضي_ريجيون": "palabra_ai.client.DEFAULT_REGION",
    "بالابرا_أي_آي_كلينت_اوتبوت_عينة_RATE": "palabra_ai.client.OUTPUT_SAMPLE_RATE",
    "بالابرا_أي_آي_ماناجيمينت_API_URL": "palabra_ai.management.API_URL",
    "بالابرا_أي_آي_ماناجيمينت_POLL_ينتيرفال": "palabra_ai.management.POLL_INTERVAL",
    "بالابرا_أي_آي_ماناجيمينت_مهلة": "palabra_ai.management.TIMEOUT",
}

IMPORT_MODULES = ['palabra_ai', 'palabra_ai.audio', 'palabra_ai.client', 'palabra_ai.events', 'palabra_ai.exc', 'palabra_ai.management', 'palabra_ai.stt', 'palabra_ai.task', 'palabra_ai.tts']
IMPORT_CHECK = r"(?<![\w.])(?:palabra_ai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PALABRA_AI_HELP = [
    "# palabra_ai - مكتبة palabra_ai للغة APL",
]

_PALABRA_AI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _palabra_ai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PALABRA_AI_CONSTS:
        return PALABRA_AI_CONSTS[word]
    if word in PALABRA_AI_FUNCS:
        return PALABRA_AI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PALABRA_AI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PALABRA_AI_TOKEN.sub(_palabra_ai_replace, text)
