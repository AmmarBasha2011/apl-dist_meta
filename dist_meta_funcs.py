"""مولّد تلقائياً — مكتبة dist_meta لـ APL.

مكتبة dist_meta للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية dist_meta، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DIST_META_FUNCS = {
    "ديست_ميتا_ديستريبوتيونس_باكاجيس_ديستريبوتيونس": "dist_meta.distributions.packages_distributions",
    "ديست_ميتا_ديستريبوتيونس_تكرار_ديستريبوتيونس": "dist_meta.distributions.iter_distributions",
    "ديست_ميتا_ديستريبوتيونس_جلب_ديستريبوتيون": "dist_meta.distributions.get_distribution",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون": "dist_meta.distributions.Distribution",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_اقرأ_ملف": "dist_meta.distributions.Distribution.read_file",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_جلب_ريكورد": "dist_meta.distributions.Distribution.get_record",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_فروم_مسار": "dist_meta.distributions.Distribution.from_path",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوت_فاوند_خطأ": "dist_meta.distributions.DistributionNotFoundError",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع": "dist_meta.distributions.DistributionType",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_اقرأ_ملف": "dist_meta.distributions.DistributionType.read_file",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_جلب_ريكورد": "dist_meta.distributions.DistributionType.get_record",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_جلب_ميتاداتا": "dist_meta.distributions.DistributionType.get_metadata",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_جلب_وهيل": "dist_meta.distributions.DistributionType.get_wheel",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_جلب_ينتري_بوينتس": "dist_meta.distributions.DistributionType.get_entry_points",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_نوع_يملك_ملف": "dist_meta.distributions.DistributionType.has_file",
    "ديست_ميتا_ديستريبوتيونس_ديستريبوتيون_يملك_ملف": "dist_meta.distributions.Distribution.has_file",
    "ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون": "dist_meta.distributions.WheelDistribution",
    "ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون_اقرأ_ملف": "dist_meta.distributions.WheelDistribution.read_file",
    "ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون_جلب_ريكورد": "dist_meta.distributions.WheelDistribution.get_record",
    "ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون_جلب_وهيل": "dist_meta.distributions.WheelDistribution.get_wheel",
    "ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون_فروم_مسار": "dist_meta.distributions.WheelDistribution.from_path",
    "ديست_ميتا_ديستريبوتيونس_وهيل_ديستريبوتيون_يملك_ملف": "dist_meta.distributions.WheelDistribution.has_file",
    "ديست_ميتا_ريكورد_ريكورد_ينتري": "dist_meta.record.RecordEntry",
    "ديست_ميتا_ريكورد_ريكورد_ينتري_اس_ريكورد_ينتري": "dist_meta.record.RecordEntry.as_record_entry",
    "ديست_ميتا_ريكورد_ريكورد_ينتري_اقرأ_بايتات": "dist_meta.record.RecordEntry.read_bytes",
    "ديست_ميتا_ريكورد_ريكورد_ينتري_اقرأ_نص": "dist_meta.record.RecordEntry.read_text",
    "ديست_ميتا_ريكورد_ريكورد_ينتري_فروم_ريكورد_ينتري": "dist_meta.record.RecordEntry.from_record_entry",
    "ديست_ميتا_ريكورد_ملف_هاش": "dist_meta.record.FileHash",
    "ديست_ميتا_ريكورد_ملف_هاش_إلى_نص": "dist_meta.record.FileHash.to_string",
    "ديست_ميتا_ريكورد_ملف_هاش_ديجيست": "dist_meta.record.FileHash.digest",
    "ديست_ميتا_ريكورد_ملف_هاش_فروم_نص": "dist_meta.record.FileHash.from_string",
    "ديست_ميتا_ريكورد_ملف_هاش_فروم_هاش": "dist_meta.record.FileHash.from_hash",
    "ديست_ميتا_ريكورد_ملف_هاش_هيكسديجيست": "dist_meta.record.FileHash.hexdigest",
    "ديست_ميتا_ميتاداتا_حمّل": "dist_meta.metadata.load",
    "ديست_ميتا_ميتاداتا_دومبس": "dist_meta.metadata.dumps",
    "ديست_ميتا_ميتاداتا_فرّغ": "dist_meta.metadata.dump",
    "ديست_ميتا_ميتاداتا_لودس": "dist_meta.metadata.loads",
    "ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج": "dist_meta.metadata_mapping.MetadataMapping",
    "ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_جلب": "dist_meta.metadata_mapping.MetadataMapping.get",
    "ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_جلب_كل": "dist_meta.metadata_mapping.MetadataMapping.get_all",
    "ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_ريبلاك": "dist_meta.metadata_mapping.MetadataMapping.replace",
    "ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_عناصر": "dist_meta.metadata_mapping.MetadataMapping.items",
    "ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_قيم": "dist_meta.metadata_mapping.MetadataMapping.values",
    "ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_مابينج_مفاتيح": "dist_meta.metadata_mapping.MetadataMapping.keys",
    "ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_يميتير": "dist_meta.metadata_mapping.MetadataEmitter",
    "ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_يميتير_أضف_بودي": "dist_meta.metadata_mapping.MetadataEmitter.add_body",
    "ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_يميتير_أضف_سينجل": "dist_meta.metadata_mapping.MetadataEmitter.add_single",
    "ديست_ميتا_ميتاداتا_مابينج_ميتاداتا_يميتير_أضف_مولتيبل": "dist_meta.metadata_mapping.MetadataEmitter.add_multiple",
    "ديست_ميتا_ميتاداتا_ميسينج_فيلد_خطأ": "dist_meta.metadata.MissingFieldError",
    "ديست_ميتا_وهيل_بارس_جينيراتور_نص": "dist_meta.wheel.parse_generator_string",
    "ديست_ميتا_وهيل_حمّل": "dist_meta.wheel.load",
    "ديست_ميتا_وهيل_دومبس": "dist_meta.wheel.dumps",
    "ديست_ميتا_وهيل_فرّغ": "dist_meta.wheel.dump",
    "ديست_ميتا_وهيل_لودس": "dist_meta.wheel.loads",
    "ديست_ميتا_ينتري_بوينتس_جلب_كل_ينتري_بوينتس": "dist_meta.entry_points.get_all_entry_points",
    "ديست_ميتا_ينتري_بوينتس_جلب_ينتري_بوينتس": "dist_meta.entry_points.get_entry_points",
    "ديست_ميتا_ينتري_بوينتس_حمّل": "dist_meta.entry_points.load",
    "ديست_ميتا_ينتري_بوينتس_دومبس": "dist_meta.entry_points.dumps",
    "ديست_ميتا_ينتري_بوينتس_فرّغ": "dist_meta.entry_points.dump",
    "ديست_ميتا_ينتري_بوينتس_كسول_حمّل": "dist_meta.entry_points.lazy_load",
    "ديست_ميتا_ينتري_بوينتس_كسول_لودس": "dist_meta.entry_points.lazy_loads",
    "ديست_ميتا_ينتري_بوينتس_ينتري_بوينت": "dist_meta.entry_points.EntryPoint",
    "ديست_ميتا_ينتري_بوينتس_ينتري_بوينت_حمّل": "dist_meta.entry_points.EntryPoint.load",
    "ديست_ميتا_ينتري_بوينتس_ينتري_بوينت_فروم_مابينج": "dist_meta.entry_points.EntryPoint.from_mapping",
}

DIST_META_CONSTS = {
    "ديست_ميتا_ديستريبوتيونس_TYPE_تشيكينج": "dist_meta.distributions.TYPE_CHECKING",
    "ديست_ميتا_ريكورد_TYPE_تشيكينج": "dist_meta.record.TYPE_CHECKING",
    "ديست_ميتا_ميتاداتا_ديليميتير": "dist_meta.metadata.DELIMITER",
    "ديست_ميتا_ميتاداتا_نيولين_MARK": "dist_meta.metadata.NEWLINE_MARK",
}

IMPORT_MODULES = ['dist_meta', 'dist_meta.distributions', 'dist_meta.entry_points', 'dist_meta.metadata', 'dist_meta.metadata_mapping', 'dist_meta.record', 'dist_meta.wheel']
IMPORT_CHECK = r"(?<![\w.])(?:dist_meta)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DIST_META_HELP = [
    "# dist_meta - مكتبة dist_meta للغة APL",
]

_DIST_META_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _dist_meta_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DIST_META_CONSTS:
        return DIST_META_CONSTS[word]
    if word in DIST_META_FUNCS:
        return DIST_META_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DIST_META_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DIST_META_TOKEN.sub(_dist_meta_replace, text)
