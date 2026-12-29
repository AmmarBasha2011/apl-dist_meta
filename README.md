Last updated: 2026-12-08

# مكتبة dist_meta للغة APL

مكتبة dist_meta للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `dist_meta`.

## التثبيت

```
عمار مكتبة تحميل dist_meta
```

أو من داخل مشروعك:

```apl
استورد dist_meta
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `dist_meta`، فلازم تكون متسطبة:

```
pip install dist-meta
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 64، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ديست_ميتا_ديستريبوتيونس_باكاجيس_ديستريبوتيونس` | `dist_meta.distributions.packages_distributions` | دالة |
| `ديست_ميتا_ديستريبوتيونس_تكرار_ديستريبوتيونس` | `dist_meta.distributions.iter_distributions` | دالة |
| `ديست_ميتا_ديستريبوتيونس_جلب_ديستريبوتيون` | `dist_meta.distributions.get_distribution` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون` | `dist_meta.distributions.Distribution` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_اقرأ_ملف` | `dist_meta.distributions.Distribution.read_file` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_جلب_ريكورد` | `dist_meta.distributions.Distribution.get_record` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_فروم_مسار` | `dist_meta.distributions.Distribution.from_path` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوت_فاوند_خطأ` | `dist_meta.distributions.DistributionNotFoundError` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع` | `dist_meta.distributions.DistributionType` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_اقرأ_ملف` | `dist_meta.distributions.DistributionType.read_file` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_جلب_ريكورد` | `dist_meta.distributions.DistributionType.get_record` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_جلب_ميتاداتا` | `dist_meta.distributions.DistributionType.get_metadata` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_جلب_وهيل` | `dist_meta.distributions.DistributionType.get_wheel` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_جلب_ينتري_بوينتس` | `dist_meta.distributions.DistributionType.get_entry_points` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_يملك_ملف` | `dist_meta.distributions.DistributionType.has_file` | دالة |
| `ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_يملك_ملف` | `dist_meta.distributions.Distribution.has_file` | دالة |
| `ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون` | `dist_meta.distributions.WheelDistribution` | دالة |
| `ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون_اقرأ_ملف` | `dist_meta.distributions.WheelDistribution.read_file` | دالة |
| `ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون_جلب_ريكورد` | `dist_meta.distributions.WheelDistribution.get_record` | دالة |
| `ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون_جلب_وهيل` | `dist_meta.distributions.WheelDistribution.get_wheel` | دالة |
| `ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون_فروم_مسار` | `dist_meta.distributions.WheelDistribution.from_path` | دالة |
| `ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون_يملك_ملف` | `dist_meta.distributions.WheelDistribution.has_file` | دالة |
| `ديست_ميتا_ريكورد_ريكورد_ينتري` | `dist_meta.record.RecordEntry` | دالة |
| `ديست_ميتا_ريكورد_ريكورد_ينتري_اس_ريكورد_ينتري` | `dist_meta.record.RecordEntry.as_record_entry` | دالة |
| `ديست_ميتا_ريكورد_ريكورد_ينتري_اقرأ_بايتات` | `dist_meta.record.RecordEntry.read_bytes` | دالة |
| `ديست_ميتا_ريكورد_ريكورد_ينتري_اقرأ_نص` | `dist_meta.record.RecordEntry.read_text` | دالة |
| `ديست_ميتا_ريكورد_ريكورد_ينتري_فروم_ريكورد_ينتري` | `dist_meta.record.RecordEntry.from_record_entry` | دالة |
| `ديست_ميتا_ريكورد_ملف_هاش` | `dist_meta.record.FileHash` | دالة |
| `ديست_ميتا_ريكورد_ملف_هاش_إلى_نص` | `dist_meta.record.FileHash.to_string` | دالة |
| `ديست_ميتا_ريكورد_ملف_هاش_ديجيست` | `dist_meta.record.FileHash.digest` | دالة |
| `ديست_ميتا_ريكورد_ملف_هاش_فروم_نص` | `dist_meta.record.FileHash.from_string` | دالة |
| `ديست_ميتا_ريكورد_ملف_هاش_فروم_هاش` | `dist_meta.record.FileHash.from_hash` | دالة |
| `ديست_ميتا_ريكورد_ملف_هاش_هيكسديجيست` | `dist_meta.record.FileHash.hexdigest` | دالة |
| `ديست_ميتا_ميتاداتا_حمّل` | `dist_meta.metadata.load` | دالة |
| `ديست_ميتا_ميتاداتا_دومبس` | `dist_meta.metadata.dumps` | دالة |
| `ديست_ميتا_ميتاداتا_فرّغ` | `dist_meta.metadata.dump` | دالة |
| `ديست_ميتا_ميتاداتا_لودس` | `dist_meta.metadata.loads` | دالة |
| `ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج` | `dist_meta.metadata_mapping.MetadataMapping` | دالة |
| `ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_جلب` | `dist_meta.metadata_mapping.MetadataMapping.get` | دالة |
| `ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_جلب_كل` | `dist_meta.metadata_mapping.MetadataMapping.get_all` | دالة |
| `ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_ريبلاك` | `dist_meta.metadata_mapping.MetadataMapping.replace` | دالة |
| `ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_عناصر` | `dist_meta.metadata_mapping.MetadataMapping.items` | دالة |
| `ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_قيم` | `dist_meta.metadata_mapping.MetadataMapping.values` | دالة |
| `ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_مفاتيح` | `dist_meta.metadata_mapping.MetadataMapping.keys` | دالة |
| `ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_يميتير` | `dist_meta.metadata_mapping.MetadataEmitter` | دالة |
| `ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_يميتير_أضف_بودي` | `dist_meta.metadata_mapping.MetadataEmitter.add_body` | دالة |
| `ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_يميتير_أضف_سينجل` | `dist_meta.metadata_mapping.MetadataEmitter.add_single` | دالة |
| `ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_يميتير_أضف_مولتيبل` | `dist_meta.metadata_mapping.MetadataEmitter.add_multiple` | دالة |
| `ديست_ميتا_ميتاداتا_ميسينج_فيلد_خطأ` | `dist_meta.metadata.MissingFieldError` | دالة |
| `ديست_ميتا_وهيل_بارس_جينيراتور_نص` | `dist_meta.wheel.parse_generator_string` | دالة |
| `ديست_ميتا_وهيل_حمّل` | `dist_meta.wheel.load` | دالة |
| `ديست_ميتا_وهيل_دومبس` | `dist_meta.wheel.dumps` | دالة |
| `ديست_ميتا_وهيل_فرّغ` | `dist_meta.wheel.dump` | دالة |
| `ديست_ميتا_وهيل_لودس` | `dist_meta.wheel.loads` | دالة |
| `ديست_ميتا_ينتري_بوينتس_جلب_كل_ينتري_بوينتس` | `dist_meta.entry_points.get_all_entry_points` | دالة |
| `ديست_ميتا_ينتري_بوينتس_جلب_ينتري_بوينتس` | `dist_meta.entry_points.get_entry_points` | دالة |
| `ديست_ميتا_ينتري_بوينتس_حمّل` | `dist_meta.entry_points.load` | دالة |
| `ديست_ميتا_ينتري_بوينتس_دومبس` | `dist_meta.entry_points.dumps` | دالة |
| `ديست_ميتا_ينتري_بوينتس_فرّغ` | `dist_meta.entry_points.dump` | دالة |
| `ديست_ميتا_ينتري_بوينتس_كسول_حمّل` | `dist_meta.entry_points.lazy_load` | دالة |
| `ديست_ميتا_ينتري_بوينتس_كسول_لودس` | `dist_meta.entry_points.lazy_loads` | دالة |
| `ديست_ميتا_ينتري_بوينتس_ينتري_بوينت` | `dist_meta.entry_points.EntryPoint` | دالة |
| `ديست_ميتا_ينتري_بوينتس_ينتري_بوينت_حمّل` | `dist_meta.entry_points.EntryPoint.load` | دالة |
| `ديست_ميتا_ينتري_بوينتس_ينتري_بوينت_فروم_مابينج` | `dist_meta.entry_points.EntryPoint.from_mapping` | دالة |
| `ديست_ميتا_ديستريبوتيونس_TYPE_تشيكينج` | `dist_meta.distributions.TYPE_CHECKING` | ثابت |
| `ديست_ميتا_ريكورد_TYPE_تشيكينج` | `dist_meta.record.TYPE_CHECKING` | ثابت |
| `ديست_ميتا_ميتاداتا_ديليميتير` | `dist_meta.metadata.DELIMITER` | ثابت |
| `ديست_ميتا_ميتاداتا_نيولين_MARK` | `dist_meta.metadata.NEWLINE_MARK` | ثابت |
