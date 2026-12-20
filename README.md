# مكتبة palabra_ai للغة APL

مكتبة palabra_ai للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `palabra_ai`.

## التثبيت

```
عمار مكتبة تحميل palabra_ai
```

أو من داخل مشروعك:

```apl
استورد palabra_ai
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `palabra_ai`، فلازم تكون متسطبة:

```
pip install palabra-ai
```

## الكلمات اللي بتضيفها

**98 عنصراً عربياً** (الدوال: 84، الثوابت: 14).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بالابرا_أي_آي_اوديو_اقرأ_واف` | `palabra_ai.audio.read_wav` | دالة |
| `بالابرا_أي_آي_اوديو_اكتب_واف` | `palabra_ai.audio.write_wav` | دالة |
| `بالابرا_أي_آي_اوديو_باسيد_تشونكس` | `palabra_ai.audio.paced_chunks` | دالة |
| `بالابرا_أي_آي_اوديو_تشونكس` | `palabra_ai.audio.chunks` | دالة |
| `بالابرا_أي_آي_اوديو_حمّل_بكم` | `palabra_ai.audio.load_pcm` | دالة |
| `بالابرا_أي_آي_تاسك_بويلد_تاسك` | `palabra_ai.task.build_task` | دالة |
| `بالابرا_أي_آي_تاسك_تشيك_فرق_2_تاسك` | `palabra_ai.task.check_delta2_task` | دالة |
| `بالابرا_أي_آي_تس_تس_سيسيون` | `palabra_ai.tts.TtsSession` | دالة |
| `بالابرا_أي_آي_تس_تس_سيسيون_أغلق` | `palabra_ai.tts.TtsSession.close` | دالة |
| `بالابرا_أي_آي_تس_تس_سيسيون_ريسيف` | `palabra_ai.tts.TtsSession.receive` | دالة |
| `بالابرا_أي_آي_تس_تس_سيسيون_سينثيسيز` | `palabra_ai.tts.TtsSession.synthesize` | دالة |
| `بالابرا_أي_آي_تس_تس_سيسيون_سيند_نص` | `palabra_ai.tts.TtsSession.send_text` | دالة |
| `بالابرا_أي_آي_تس_تس_سيسيون_كانسيل` | `palabra_ai.tts.TtsSession.cancel` | دالة |
| `بالابرا_أي_آي_تس_تس_مقطع` | `palabra_ai.tts.TtsChunk` | دالة |
| `بالابرا_أي_آي_ست_ست_ترانسكريبت` | `palabra_ai.stt.SttTranscript` | دالة |
| `بالابرا_أي_آي_ست_ست_سيسيون` | `palabra_ai.stt.SttSession` | دالة |
| `بالابرا_أي_آي_ست_ست_سيسيون_أغلق` | `palabra_ai.stt.SttSession.close` | دالة |
| `بالابرا_أي_آي_ست_ست_سيسيون_ريسيف` | `palabra_ai.stt.SttSession.receive` | دالة |
| `بالابرا_أي_آي_ست_ست_سيسيون_سيند_اوديو` | `palabra_ai.stt.SttSession.send_audio` | دالة |
| `بالابرا_أي_آي_ست_ست_سيسيون_سيند_بكم` | `palabra_ai.stt.SttSession.send_pcm` | دالة |
| `بالابرا_أي_آي_ست_ست_سيسيون_سيند_ملف` | `palabra_ai.stt.SttSession.send_file` | دالة |
| `بالابرا_أي_آي_كلينت_بالابرا` | `palabra_ai.client.Palabra` | دالة |
| `بالابرا_أي_آي_كلينت_بالابرا_اترانسلات_ملف` | `palabra_ai.client.Palabra.atranslate_file` | دالة |
| `بالابرا_أي_آي_كلينت_بالابرا_ترانسلات_ملف` | `palabra_ai.client.Palabra.translate_file` | دالة |
| `بالابرا_أي_آي_كلينت_بالابرا_ترجمة` | `palabra_ai.client.Palabra.translation` | دالة |
| `بالابرا_أي_آي_كلينت_بالابرا_تس` | `palabra_ai.client.Palabra.tts` | دالة |
| `بالابرا_أي_آي_كلينت_بالابرا_ست` | `palabra_ai.client.Palabra.stt` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون` | `palabra_ai.client.TranslationSession` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_أغلق` | `palabra_ai.client.TranslationSession.close` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_باوس` | `palabra_ai.client.TranslationSession.pause` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_جلب_تاسك` | `palabra_ai.client.TranslationSession.get_task` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_ريس_عند_خطأ` | `palabra_ai.client.TranslationSession.raise_on_error` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_ريسوم` | `palabra_ai.client.TranslationSession.resume` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_ريسيف` | `palabra_ai.client.TranslationSession.receive` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_سبيك` | `palabra_ai.client.TranslationSession.speak` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_سيند_اوديو` | `palabra_ai.client.TranslationSession.send_audio` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_سيند_بكم` | `palabra_ai.client.TranslationSession.send_pcm` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_سيند_ملف` | `palabra_ai.client.TranslationSession.send_file` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_ضبط_تاسك` | `palabra_ai.client.TranslationSession.set_task` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_نهاية` | `palabra_ai.client.TranslationSession.end` | دالة |
| `بالابرا_أي_آي_كلينت_ترجمة_سيسيون_ينتيروبت` | `palabra_ai.client.TranslationSession.interrupt` | دالة |
| `بالابرا_أي_آي_كلينت_ريجيون` | `palabra_ai.client.Region` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_اقرأ_عينة` | `palabra_ai.management.read_sample` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_بروبليمس` | `palabra_ai.management.problems` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_تشيك` | `palabra_ai.management.check` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_جلوساري` | `palabra_ai.management.Glossary` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_جلوساري_فروم_ابي` | `palabra_ai.management.Glossary.from_api` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_جلوساريس_API` | `palabra_ai.management.GlossariesAPI` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_إنشاء` | `palabra_ai.management.GlossariesAPI.create` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_احذف` | `palabra_ai.management.GlossariesAPI.delete` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_جلب` | `palabra_ai.management.GlossariesAPI.get` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_حدّث` | `palabra_ai.management.GlossariesAPI.update` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_دونلود` | `palabra_ai.management.GlossariesAPI.download` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_جلوساريس_API_قائمة` | `palabra_ai.management.GlossariesAPI.list` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_فويسيس_API` | `palabra_ai.management.VoicesAPI` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_فويسيس_API_إنشاء` | `palabra_ai.management.VoicesAPI.create` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_فويسيس_API_احذف` | `palabra_ai.management.VoicesAPI.delete` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_فويسيس_API_انتظار_ريدي` | `palabra_ai.management.VoicesAPI.wait_ready` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_فويسيس_API_بويلتين` | `palabra_ai.management.VoicesAPI.builtin` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_فويسيس_API_جلب` | `palabra_ai.management.VoicesAPI.get` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_فويسيس_API_حدّث` | `palabra_ai.management.VoicesAPI.update` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_فويسيس_API_قائمة` | `palabra_ai.management.VoicesAPI.list` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_فويك` | `palabra_ai.management.Voice` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_فويك_فروم_ابي` | `palabra_ai.management.Voice.from_api` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_ماناجيمينت_API` | `palabra_ai.management.ManagementAPI` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_ماناجيمينت_API_باجيس` | `palabra_ai.management.ManagementAPI.pages` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_ماناجيمينت_API_ريكويست` | `palabra_ai.management.ManagementAPI.request` | دالة |
| `بالابرا_أي_آي_ماناجيمينت_ينتريس_إلى_كسف` | `palabra_ai.management.entries_to_csv` | دالة |
| `بالابرا_أي_آي_يفينتس_اوديو` | `palabra_ai.events.Audio` | دالة |
| `بالابرا_أي_آي_يفينتس_بارس_يفينت` | `palabra_ai.events.parse_event` | دالة |
| `بالابرا_أي_آي_يفينتس_تاسك_ستاتوس` | `palabra_ai.events.TaskStatus` | دالة |
| `بالابرا_أي_آي_يفينتس_تاسك_معلومات` | `palabra_ai.events.TaskInfo` | دالة |
| `بالابرا_أي_آي_يفينتس_تدفق_نهاية` | `palabra_ai.events.StreamEnd` | دالة |
| `بالابرا_أي_آي_يفينتس_ترانسكريبت` | `palabra_ai.events.Transcript` | دالة |
| `بالابرا_أي_آي_يفينتس_راو` | `palabra_ai.events.Raw` | دالة |
| `بالابرا_أي_آي_يفينتس_سيرفير_خطأ` | `palabra_ai.events.ServerError` | دالة |
| `بالابرا_أي_آي_يفينتس_سيرفير_وارنينج` | `palabra_ai.events.ServerWarning` | دالة |
| `بالابرا_أي_آي_يفينتس_يفينت` | `palabra_ai.events.Event` | دالة |
| `بالابرا_أي_آي_يكسك_ابي_خطأ` | `palabra_ai.exc.ApiError` | دالة |
| `بالابرا_أي_آي_يكسك_اوث_خطأ` | `palabra_ai.exc.AuthError` | دالة |
| `بالابرا_أي_آي_يكسك_بالابرا_خطأ` | `palabra_ai.exc.PalabraError` | دالة |
| `بالابرا_أي_آي_يكسك_تاسك_خطأ` | `palabra_ai.exc.TaskError` | دالة |
| `بالابرا_أي_آي_يكسك_سيسيون_خطأ` | `palabra_ai.exc.SessionError` | دالة |
| `بالابرا_أي_آي_يكسك_نوت_ريدي_خطأ` | `palabra_ai.exc.NotReadyError` | دالة |
| `بالابرا_أي_آي_CHUNK_MS` | `palabra_ai.CHUNK_MS` | ثابت |
| `بالابرا_أي_آي_اوتبوت_عينة_RATE` | `palabra_ai.OUTPUT_SAMPLE_RATE` | ثابت |
| `بالابرا_أي_آي_اوديو_CHUNK_MS` | `palabra_ai.audio.CHUNK_MS` | ثابت |
| `بالابرا_أي_آي_اوديو_اوتبوت_عينة_RATE` | `palabra_ai.audio.OUTPUT_SAMPLE_RATE` | ثابت |
| `بالابرا_أي_آي_تاسك_ديلتا2_MODEL` | `palabra_ai.task.DELTA2_MODEL` | ثابت |
| `بالابرا_أي_آي_تس_MAX_TEXT_LEN` | `palabra_ai.tts.MAX_TEXT_LEN` | ثابت |
| `بالابرا_أي_آي_ست_افتراضي_عينة_RATE` | `palabra_ai.stt.DEFAULT_SAMPLE_RATE` | ثابت |
| `بالابرا_أي_آي_كلينت_READY_مهلة` | `palabra_ai.client.READY_TIMEOUT` | ثابت |
| `بالابرا_أي_آي_كلينت_TYPE_تشيكينج` | `palabra_ai.client.TYPE_CHECKING` | ثابت |
| `بالابرا_أي_آي_كلينت_افتراضي_ريجيون` | `palabra_ai.client.DEFAULT_REGION` | ثابت |
| `بالابرا_أي_آي_كلينت_اوتبوت_عينة_RATE` | `palabra_ai.client.OUTPUT_SAMPLE_RATE` | ثابت |
| `بالابرا_أي_آي_ماناجيمينت_API_URL` | `palabra_ai.management.API_URL` | ثابت |
| `بالابرا_أي_آي_ماناجيمينت_POLL_ينتيرفال` | `palabra_ai.management.POLL_INTERVAL` | ثابت |
| `بالابرا_أي_آي_ماناجيمينت_مهلة` | `palabra_ai.management.TIMEOUT` | ثابت |
