# مكتبة cog للغة APL

مكتبة cog للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cog`.

## التثبيت

```
عمار مكتبة تحميل cog
```

أو من داخل مشروعك:

```apl
استورد cog
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cog`، فلازم تكون متسطبة:

```
pip install cog
```

## الكلمات اللي بتضيفها

**41 عنصراً عربياً** (الدوال: 40، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كوج_أنواع_URL_مسار` | `cog.types.URLPath` | دالة |
| `كوج_أنواع_URL_مسار_كونفيرت` | `cog.types.URLPath.convert` | دالة |
| `كوج_أنواع_URL_مسار_ونلينك` | `cog.types.URLPath.unlink` | دالة |
| `كوج_أنواع_URL_ملف` | `cog.types.URLFile` | دالة |
| `كوج_أنواع_اسينك_كونكاتينات_مكرر` | `cog.types.AsyncConcatenateIterator` | دالة |
| `كوج_أنواع_جلب_فيلينام` | `cog.types.get_filename` | دالة |
| `كوج_أنواع_سيكريت` | `cog.types.Secret` | دالة |
| `كوج_أنواع_سيكريت_جلب_سيكريت_قيمة` | `cog.types.Secret.get_secret_value` | دالة |
| `كوج_أنواع_كونكاتينات_مكرر` | `cog.types.ConcatenateIterator` | دالة |
| `كوج_أنواع_مسار` | `cog.types.Path` | دالة |
| `كوج_أنواع_مسار_فاليدات` | `cog.types.Path.validate` | دالة |
| `كوج_أنواع_ملف` | `cog.types.File` | دالة |
| `كوج_أنواع_ملف_فاليدات` | `cog.types.File.validate` | دالة |
| `كوج_بريديكتور_أساس_بريديكتور` | `cog.predictor.BasePredictor` | دالة |
| `كوج_بريديكتور_أساس_رونير` | `cog.predictor.BaseRunner` | دالة |
| `كوج_بريديكتور_أساس_رونير_بريديكت` | `cog.predictor.BaseRunner.predict` | دالة |
| `كوج_بريديكتور_أساس_رونير_ريكورد_متري` | `cog.predictor.BaseRunner.record_metric` | دالة |
| `كوج_بريديكتور_أساس_رونير_سيتوب` | `cog.predictor.BaseRunner.setup` | دالة |
| `كوج_بريديكتور_أساس_رونير_شغّل` | `cog.predictor.BaseRunner.run` | دالة |
| `كوج_بريديكتور_حمّل_بريديكتور_فروم_ريف` | `cog.predictor.load_predictor_from_ref` | دالة |
| `كوج_بريديكتور_يكستراكت_سيتوب_ويغتس` | `cog.predictor.extract_setup_weights` | دالة |
| `كوج_بريديكتور_يملك_سيتوب_ويغتس` | `cog.predictor.has_setup_weights` | دالة |
| `كوج_ستريمينج` | `cog.streaming` | دالة |
| `كوج_سوبريس_اوتبوت_سوبريس_اوتبوت` | `cog.suppress_output.suppress_output` | دالة |
| `كوج_سيرفير_هتب_نمط` | `cog.server.http.Mode` | دالة |
| `كوج_كودير_كودير` | `cog.coder.Coder` | دالة |
| `كوج_كودير_كودير_ديكود` | `cog.coder.Coder.decode` | دالة |
| `كوج_كودير_كودير_ريجيستير` | `cog.coder.Coder.register` | دالة |
| `كوج_كودير_كودير_فاكتوري` | `cog.coder.Coder.factory` | دالة |
| `كوج_كودير_كودير_لوكوب` | `cog.coder.Coder.lookup` | دالة |
| `كوج_كودير_كودير_ينكود` | `cog.coder.Coder.encode` | دالة |
| `كوج_كورينت_سكوب` | `cog.current_scope` | دالة |
| `كوج_كونكورينت` | `cog.concurrent` | دالة |
| `كوج_موديل_أساس_موديل` | `cog.model.BaseModel` | دالة |
| `كوج_نمط_نمط` | `cog.mode.Mode` | دالة |
| `كوج_يرورس_إعداد_دويس_نوت_يكسيست` | `cog.errors.ConfigDoesNotExist` | دالة |
| `كوج_يرورس_بريديكتور_نوت_ضبط` | `cog.errors.PredictorNotSet` | دالة |
| `كوج_يرورس_كوج_خطأ` | `cog.errors.CogError` | دالة |
| `كوج_ينبوت_فيلد_معلومات` | `cog.input.FieldInfo` | دالة |
| `كوج_ينبوت_ينبوت` | `cog.input.Input` | دالة |
| `كوج_أنواع_فيلينام_MAX_طول` | `cog.types.FILENAME_MAX_LENGTH` | ثابت |
