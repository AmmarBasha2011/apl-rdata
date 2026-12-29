Last updated: 2026-12-05

# مكتبة rdata للغة APL

مكتبة rdata للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `rdata`.

## التثبيت

```
عمار مكتبة تحميل rdata
```

أو من داخل مشروعك:

```apl
استورد rdata
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `rdata`، فلازم تكون متسطبة:

```
pip install rdata
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 20، الثوابت: 10).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `رداتا_كونفيرسيون_إلى_ر_بويلد_ر_حرف` | `rdata.conversion.to_r.build_r_char` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_بويلد_ر_قائمة` | `rdata.conversion.to_r.build_r_list` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_بويلد_ر_وبجيكت` | `rdata.conversion.to_r.build_r_object` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_داتافرام_كونستروكتور` | `rdata.conversion.to_r.dataframe_constructor` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_رانجينديكس_كونستروكتور` | `rdata.conversion.to_r.rangeindex_constructor` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_كاتيجوريكال_كونستروكتور` | `rdata.conversion.to_r.categorical_constructor` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_كونفيرت_بد_اري_إلى_نب_اري` | `rdata.conversion.to_r.convert_pd_array_to_np_array` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_كونفيرت_بيثون_إلى_ر_بيانات` | `rdata.conversion.to_r.convert_python_to_r_data` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_كونفيرت_بيثون_إلى_ر_وبجيكت` | `rdata.conversion.to_r.convert_python_to_r_object` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_كونفيرتير_فروم_بيثون_إلى_R` | `rdata.conversion.to_r.ConverterFromPythonToR` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_كونفيرتير_فروم_بيثون_إلى_R_كونفيرت_إلى_ر_اتريبوتيس` | `rdata.conversion.to_r.ConverterFromPythonToR.convert_to_r_attributes` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_كونفيرتير_فروم_بيثون_إلى_R_كونفيرت_إلى_ر_بيانات` | `rdata.conversion.to_r.ConverterFromPythonToR.convert_to_r_data` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_كونفيرتير_فروم_بيثون_إلى_R_كونفيرت_إلى_ر_سيم` | `rdata.conversion.to_r.ConverterFromPythonToR.convert_to_r_sym` | دالة |
| `رداتا_كونفيرسيون_إلى_ر_كونفيرتير_فروم_بيثون_إلى_R_كونفيرت_إلى_ر_وبجيكت` | `rdata.conversion.to_r.ConverterFromPythonToR.convert_to_r_object` | دالة |
| `رداتا_ميسينج_جلب_نا_قيمة` | `rdata.missing.get_na_value` | دالة |
| `رداتا_ميسينج_ماسك_نا_قيم` | `rdata.missing.mask_na_values` | دالة |
| `رداتا_ميسينج_هل_نا` | `rdata.missing.is_na` | دالة |
| `رداتا_ونبارسير_ونبارس_بيانات` | `rdata.unparser.unparse_data` | دالة |
| `رداتا_ونبارسير_ونبارس_فيليوبج` | `rdata.unparser.unparse_fileobj` | دالة |
| `رداتا_ونبارسير_ونبارس_ملف` | `rdata.unparser.unparse_file` | دالة |
| `رداتا_TYPE_تشيكينج` | `rdata.TYPE_CHECKING` | ثابت |
| `رداتا_كونفيرسيون_إلى_ر_R_FLOAT_NA` | `rdata.conversion.to_r.R_FLOAT_NA` | ثابت |
| `رداتا_كونفيرسيون_إلى_ر_R_مينيموم_فيرسيون_WITH_التريب` | `rdata.conversion.to_r.R_MINIMUM_VERSION_WITH_ALTREP` | ثابت |
| `رداتا_كونفيرسيون_إلى_ر_R_مينيموم_فيرسيون_WITH_ينكودينج` | `rdata.conversion.to_r.R_MINIMUM_VERSION_WITH_ENCODING` | ثابت |
| `رداتا_كونفيرسيون_إلى_ر_TYPE_تشيكينج` | `rdata.conversion.to_r.TYPE_CHECKING` | ثابت |
| `رداتا_كونفيرسيون_إلى_ر_افتراضي_R_فيرسيون_سيرياليزيد` | `rdata.conversion.to_r.DEFAULT_R_VERSION_SERIALIZED` | ثابت |
| `رداتا_كونفيرسيون_إلى_ر_افتراضي_فورمات_فيرسيون` | `rdata.conversion.to_r.DEFAULT_FORMAT_VERSION` | ثابت |
| `رداتا_ميسينج_R_FLOAT_NA` | `rdata.missing.R_FLOAT_NA` | ثابت |
| `رداتا_ميسينج_TYPE_تشيكينج` | `rdata.missing.TYPE_CHECKING` | ثابت |
| `رداتا_ونبارسير_TYPE_تشيكينج` | `rdata.unparser.TYPE_CHECKING` | ثابت |
