Last updated: 2026-12-04

# مكتبة logtail_python للغة APL

مكتبة logtail للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `logtail`.

## التثبيت

```
عمار مكتبة تحميل logtail_python
```

أو من داخل مشروعك:

```apl
استورد logtail
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `logtail`، فلازم تكون متسطبة:

```
pip install logtail-python
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 22، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `لوجتيل_رق_وركير` | `logtail.rq.Worker` | دالة |
| `لوجتيل_رق_وركير_بيرفورم_جوب` | `logtail.rq.Worker.perform_job` | دالة |
| `لوجتيل_فرام_إنشاء_فرام` | `logtail.frame.create_frame` | دالة |
| `لوجتيل_فلوشير_ترانسبورت_فرام` | `logtail.flusher.TransportFrame` | دالة |
| `لوجتيل_فلوشير_فلوش_وركير` | `logtail.flusher.FlushWorker` | دالة |
| `لوجتيل_فلوشير_فلوش_وركير_ستيب` | `logtail.flusher.FlushWorker.step` | دالة |
| `لوجتيل_فلوشير_فلوش_وركير_شغّل` | `logtail.flusher.FlushWorker.run` | دالة |
| `لوجتيل_فلوشير_فلوش_وركير_فلوش` | `logtail.flusher.FlushWorker.flush` | دالة |
| `لوجتيل_فلوشير_ين_فلوش_وركير` | `logtail.flusher.in_flush_worker` | دالة |
| `لوجتيل_فورماتير_لوجتيل_فورماتير` | `logtail.formatter.LogtailFormatter` | دالة |
| `لوجتيل_فورماتير_لوجتيل_فورماتير_فورمات` | `logtail.formatter.LogtailFormatter.format` | دالة |
| `لوجتيل_هاندلير_لوجتيل_هاندلير` | `logtail.handler.LogtailHandler` | دالة |
| `لوجتيل_هاندلير_لوجتيل_هاندلير_فلوش` | `logtail.handler.LogtailHandler.flush` | دالة |
| `لوجتيل_هاندلير_لوجتيل_هاندلير_يميت` | `logtail.handler.LogtailHandler.emit` | دالة |
| `لوجتيل_هاندلير_لوجتيل_هاندلير_ينسور_فلوش_ثريد_اليف` | `logtail.handler.LogtailHandler.ensure_flush_thread_alive` | دالة |
| `لوجتيل_هيلبيرس_لوجتيل_كونتيكست` | `logtail.helpers.LogtailContext` | دالة |
| `لوجتيل_هيلبيرس_لوجتيل_كونتيكست_اطوِ` | `logtail.helpers.LogtailContext.collapse` | دالة |
| `لوجتيل_هيلبيرس_لوجتيل_كونتيكست_كونتيكست` | `logtail.helpers.LogtailContext.context` | دالة |
| `لوجتيل_هيلبيرس_لوجتيل_كونتيكست_يكسيستس` | `logtail.helpers.LogtailContext.exists` | دالة |
| `لوجتيل_وبلودير_فاك_500` | `logtail.uploader.Fake500` | دالة |
| `لوجتيل_وبلودير_وبلودير` | `logtail.uploader.Uploader` | دالة |
| `لوجتيل_وبلودير_وبلودير_ريسيت` | `logtail.uploader.Uploader.reset` | دالة |
| `لوجتيل_هاندلير_افتراضي_CHECK_ينتيرفال` | `logtail.handler.DEFAULT_CHECK_INTERVAL` | ثابت |
| `لوجتيل_هاندلير_افتراضي_DROP_EXTRA_يفينتس` | `logtail.handler.DEFAULT_DROP_EXTRA_EVENTS` | ثابت |
| `لوجتيل_هاندلير_افتراضي_FLUSH_مهلة` | `logtail.handler.DEFAULT_FLUSH_TIMEOUT` | ثابت |
| `لوجتيل_هاندلير_افتراضي_FLUSH_ينتيرفال` | `logtail.handler.DEFAULT_FLUSH_INTERVAL` | ثابت |
| `لوجتيل_هاندلير_افتراضي_HOST` | `logtail.handler.DEFAULT_HOST` | ثابت |
| `لوجتيل_هاندلير_افتراضي_RAISE_يكسيبتيونس` | `logtail.handler.DEFAULT_RAISE_EXCEPTIONS` | ثابت |
| `لوجتيل_هاندلير_افتراضي_بوفير_كاباسيتي` | `logtail.handler.DEFAULT_BUFFER_CAPACITY` | ثابت |
| `لوجتيل_هاندلير_افتراضي_تضمين_EXTRA_اتريبوتيس` | `logtail.handler.DEFAULT_INCLUDE_EXTRA_ATTRIBUTES` | ثابت |
| `لوجتيل_هاندلير_افتراضي_مهلة` | `logtail.handler.DEFAULT_TIMEOUT` | ثابت |
