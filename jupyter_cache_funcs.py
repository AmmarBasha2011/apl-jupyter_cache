"""مولّد تلقائياً — مكتبة jupyter_cache لـ APL.

مكتبة jupyter_cache للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية jupyter_cache، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

JUPYTER_CACHE_FUNCS = {
    "جوبيتير_ذاكرة_مؤقتة_أساس_بروجيكت_نب": "jupyter_cache.base.ProjectNb",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد": "jupyter_cache.base.JupyterCacheAbstract",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_أضف_نب_إلى_بروجيكت": "jupyter_cache.base.JupyterCacheAbstract.add_nb_to_project",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_احذف_نب_فروم_بروجيكت": "jupyter_cache.base.JupyterCacheAbstract.remove_nb_from_project",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_امسح_ذاكرة_مؤقتة": "jupyter_cache.base.JupyterCacheAbstract.clear_cache",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_جلب_بروجيكت_ريكورد": "jupyter_cache.base.JupyterCacheAbstract.get_project_record",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_جلب_بروجيكت_نوتيبوك": "jupyter_cache.base.JupyterCacheAbstract.get_project_notebook",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_جلب_ذاكرة_مؤقتة_بوندل": "jupyter_cache.base.JupyterCacheAbstract.get_cache_bundle",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_جلب_ذاكرة_مؤقتة_ريكورد": "jupyter_cache.base.JupyterCacheAbstract.get_cache_record",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_جلب_فيرسيون": "jupyter_cache.base.JupyterCacheAbstract.get_version",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_جلب_مخزّن_بروجيكت_نب": "jupyter_cache.base.JupyterCacheAbstract.get_cached_project_nb",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_ديف_نبفيل_ويث_ذاكرة_مؤقتة": "jupyter_cache.base.JupyterCacheAbstract.diff_nbfile_with_cache",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_ديف_نبنود_ويث_ذاكرة_مؤقتة": "jupyter_cache.base.JupyterCacheAbstract.diff_nbnode_with_cache",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_ذاكرة_مؤقتة_ارتيفاكتس_تيمباث": "jupyter_cache.base.JupyterCacheAbstract.cache_artefacts_temppath",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_ذاكرة_مؤقتة_نوتيبوك_بوندل": "jupyter_cache.base.JupyterCacheAbstract.cache_notebook_bundle",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_ذاكرة_مؤقتة_نوتيبوك_ملف": "jupyter_cache.base.JupyterCacheAbstract.cache_notebook_file",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_طابق_ذاكرة_مؤقتة_ملف": "jupyter_cache.base.JupyterCacheAbstract.match_cache_file",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_طابق_ذاكرة_مؤقتة_نوتيبوك": "jupyter_cache.base.JupyterCacheAbstract.match_cache_notebook",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_قائمة_بروجيكت_ريكوردس": "jupyter_cache.base.JupyterCacheAbstract.list_project_records",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_قائمة_ذاكرة_مؤقتة_ريكوردس": "jupyter_cache.base.JupyterCacheAbstract.list_cache_records",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_قائمة_ونيكسيكوتيد": "jupyter_cache.base.JupyterCacheAbstract.list_unexecuted",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_ميرج_طابق_ينتو_ملف": "jupyter_cache.base.JupyterCacheAbstract.merge_match_into_file",
    "جوبيتير_ذاكرة_مؤقتة_أساس_جوبيتير_ذاكرة_مؤقتة_مجرد_ميرج_طابق_ينتو_نوتيبوك": "jupyter_cache.base.JupyterCacheAbstract.merge_match_into_notebook",
    "جوبيتير_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_بوندل_اوت": "jupyter_cache.base.CacheBundleOut",
    "جوبيتير_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_بوندل_ين": "jupyter_cache.base.CacheBundleIn",
    "جوبيتير_ذاكرة_مؤقتة_أساس_ريتريفال_خطأ": "jupyter_cache.base.RetrievalError",
    "جوبيتير_ذاكرة_مؤقتة_أساس_كاتشينج_خطأ": "jupyter_cache.base.CachingError",
    "جوبيتير_ذاكرة_مؤقتة_أساس_نب_ارتيفاكتس_مجرد": "jupyter_cache.base.NbArtifactsAbstract",
    "جوبيتير_ذاكرة_مؤقتة_أساس_نب_فاليديتي_خطأ": "jupyter_cache.base.NbValidityError",
    "جوبيتير_ذاكرة_مؤقتة_جلب_ذاكرة_مؤقتة": "jupyter_cache.get_cache",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_إنشاء_دب": "jupyter_cache.cache.db.create_db",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_تاريخ_ووقت_وتكنو": "jupyter_cache.cache.db.datetime_utcnow",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_جلب_فيرسيون": "jupyter_cache.cache.db.get_version",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_سيتينج": "jupyter_cache.cache.db.Setting",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_سيتينج_جلب_قاموس": "jupyter_cache.cache.db.Setting.get_dict",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_سيتينج_جلب_قيمة": "jupyter_cache.cache.db.Setting.get_value",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_سيتينج_ضبط_قيمة": "jupyter_cache.cache.db.Setting.set_value",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_سيسيون_كونتيكست": "jupyter_cache.cache.db.session_context",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد": "jupyter_cache.cache.db.NbProjectRecord",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_إلى_قاموس": "jupyter_cache.cache.db.NbProjectRecord.to_dict",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_إنشاء_ريكورد": "jupyter_cache.cache.db.NbProjectRecord.create_record",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_احذف_بكس": "jupyter_cache.cache.db.NbProjectRecord.remove_pks",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_احذف_تراسيباكس": "jupyter_cache.cache.db.NbProjectRecord.remove_tracebacks",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_احذف_وريس": "jupyter_cache.cache.db.NbProjectRecord.remove_uris",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_ريكورد_فروم_بك": "jupyter_cache.cache.db.NbProjectRecord.record_from_pk",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_ريكورد_فروم_وري": "jupyter_cache.cache.db.NbProjectRecord.record_from_uri",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_ريكوردس_كل": "jupyter_cache.cache.db.NbProjectRecord.records_all",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_ضبط_تراسيباك": "jupyter_cache.cache.db.NbProjectRecord.set_traceback",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_فاليدات_اسيتس": "jupyter_cache.cache.db.NbProjectRecord.validate_assets",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_فاليدات_اقرأ_بيانات": "jupyter_cache.cache.db.NbProjectRecord.validate_read_data",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_فاليداتور_اسيتس": "jupyter_cache.cache.db.NbProjectRecord.validator_assets",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_بروجيكت_ريكورد_فورمات_قاموس": "jupyter_cache.cache.db.NbProjectRecord.format_dict",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد": "jupyter_cache.cache.db.NbCacheRecord",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_إلى_قاموس": "jupyter_cache.cache.db.NbCacheRecord.to_dict",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_إنشاء_ريكورد": "jupyter_cache.cache.db.NbCacheRecord.create_record",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_احذف_ريكورد": "jupyter_cache.cache.db.NbCacheRecord.remove_record",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_احذف_ريكوردس": "jupyter_cache.cache.db.NbCacheRecord.remove_records",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_تاوتش": "jupyter_cache.cache.db.NbCacheRecord.touch",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_تاوتش_مفتاح_تجزئة": "jupyter_cache.cache.db.NbCacheRecord.touch_hashkey",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_ريكورد_فروم_بك": "jupyter_cache.cache.db.NbCacheRecord.record_from_pk",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_ريكورد_فروم_مفتاح_تجزئة": "jupyter_cache.cache.db.NbCacheRecord.record_from_hashkey",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_ريكوردس_إلى_احذف": "jupyter_cache.cache.db.NbCacheRecord.records_to_delete",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_ريكوردس_فروم_وري": "jupyter_cache.cache.db.NbCacheRecord.records_from_uri",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_ريكوردس_كل": "jupyter_cache.cache.db.NbCacheRecord.records_all",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_نب_ذاكرة_مؤقتة_ريكورد_فورمات_قاموس": "jupyter_cache.cache.db.NbCacheRecord.format_dict",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس": "jupyter_cache.cache.main.JupyterCacheBase",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_أضف_نب_إلى_بروجيكت": "jupyter_cache.cache.main.JupyterCacheBase.add_nb_to_project",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_إنشاء_هاشيد_نوتيبوك": "jupyter_cache.cache.main.JupyterCacheBase.create_hashed_notebook",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_احذف_ذاكرة_مؤقتة": "jupyter_cache.cache.main.JupyterCacheBase.remove_cache",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_احذف_نب_فروم_بروجيكت": "jupyter_cache.cache.main.JupyterCacheBase.remove_nb_from_project",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_امسح_ذاكرة_مؤقتة": "jupyter_cache.cache.main.JupyterCacheBase.clear_cache",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_ترونكات_كاتشيس": "jupyter_cache.cache.main.JupyterCacheBase.truncate_caches",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_تشانج_ذاكرة_مؤقتة_حد": "jupyter_cache.cache.main.JupyterCacheBase.change_cache_limit",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_جلب_بروجيكت_ريكورد": "jupyter_cache.cache.main.JupyterCacheBase.get_project_record",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_جلب_بروجيكت_نوتيبوك": "jupyter_cache.cache.main.JupyterCacheBase.get_project_notebook",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_جلب_ذاكرة_مؤقتة_بوندل": "jupyter_cache.cache.main.JupyterCacheBase.get_cache_bundle",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_جلب_ذاكرة_مؤقتة_حد": "jupyter_cache.cache.main.JupyterCacheBase.get_cache_limit",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_جلب_ذاكرة_مؤقتة_ريكورد": "jupyter_cache.cache.main.JupyterCacheBase.get_cache_record",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_جلب_فيرسيون": "jupyter_cache.cache.main.JupyterCacheBase.get_version",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_جلب_مخزّن_بروجيكت_نب": "jupyter_cache.cache.main.JupyterCacheBase.get_cached_project_nb",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_ديف_نبنود_ويث_ذاكرة_مؤقتة": "jupyter_cache.cache.main.JupyterCacheBase.diff_nbnode_with_cache",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_ارتيفاكتس_تيمباث": "jupyter_cache.cache.main.JupyterCacheBase.cache_artefacts_temppath",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_نوتيبوك_بوندل": "jupyter_cache.cache.main.JupyterCacheBase.cache_notebook_bundle",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_ذاكرة_مؤقتة_نوتيبوك_ملف": "jupyter_cache.cache.main.JupyterCacheBase.cache_notebook_file",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_طابق_ذاكرة_مؤقتة_نوتيبوك": "jupyter_cache.cache.main.JupyterCacheBase.match_cache_notebook",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_قائمة_بروجيكت_ريكوردس": "jupyter_cache.cache.main.JupyterCacheBase.list_project_records",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_قائمة_ذاكرة_مؤقتة_ريكوردس": "jupyter_cache.cache.main.JupyterCacheBase.list_cache_records",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_قائمة_ونيكسيكوتيد": "jupyter_cache.cache.main.JupyterCacheBase.list_unexecuted",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_جوبيتير_ذاكرة_مؤقتة_أساس_ميرج_طابق_ينتو_نوتيبوك": "jupyter_cache.cache.main.JupyterCacheBase.merge_match_into_notebook",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_نب_ارتيفاكتس": "jupyter_cache.cache.main.NbArtifacts",
    "جوبيتير_ذاكرة_مؤقتة_ريديرس_جلب_ريدير": "jupyter_cache.readers.get_reader",
    "جوبيتير_ذاكرة_مؤقتة_ريديرس_جوبيتيكست_ريدير": "jupyter_cache.readers.jupytext_reader",
    "جوبيتير_ذاكرة_مؤقتة_ريديرس_قائمة_ريديرس": "jupyter_cache.readers.list_readers",
    "جوبيتير_ذاكرة_مؤقتة_ريديرس_نب_اقرأ_خطأ": "jupyter_cache.readers.NbReadError",
    "جوبيتير_ذاكرة_مؤقتة_ريديرس_نبف_ريدير": "jupyter_cache.readers.nbf_reader",
    "جوبيتير_ذاكرة_مؤقتة_كلي_خيارات_EXEC_FORCE": "jupyter_cache.cli.options.EXEC_FORCE",
    "جوبيتير_ذاكرة_مؤقتة_كلي_خيارات_افتراضي_ذاكرة_مؤقتة_مسار": "jupyter_cache.cli.options.default_cache_path",
    "جوبيتير_ذاكرة_مؤقتة_كلي_خيارات_رد_نداء_اوتوكومبليت": "jupyter_cache.cli.options.callback_autocomplete",
    "جوبيتير_ذاكرة_مؤقتة_كلي_خيارات_رد_نداء_برينت_ذاكرة_مؤقتة_مسار": "jupyter_cache.cli.options.callback_print_cache_path",
    "جوبيتير_ذاكرة_مؤقتة_كلي_خيارات_ضبط_سجل_ليفيل": "jupyter_cache.cli.options.set_log_level",
    "جوبيتير_ذاكرة_مؤقتة_كلي_خيارات_كونفيرم_احذف_كل": "jupyter_cache.cli.options.confirm_remove_all",
    "جوبيتير_ذاكرة_مؤقتة_كلي_خيارات_كونفيرم_ينفاليدات_كل": "jupyter_cache.cli.options.confirm_invalidate_all",
    "جوبيتير_ذاكرة_مؤقتة_كلي_ذاكرة_مؤقتة_كونتيكست": "jupyter_cache.cli.CacheContext",
    "جوبيتير_ذاكرة_مؤقتة_كلي_ذاكرة_مؤقتة_كونتيكست_جلب_ذاكرة_مؤقتة": "jupyter_cache.cli.CacheContext.get_cache",
    "جوبيتير_ذاكرة_مؤقتة_كلي_ذاكرة_مؤقتة_كونتيكست_ضبط_ذاكرة_مؤقتة_مسار": "jupyter_cache.cli.CacheContext.set_cache_path",
    "جوبيتير_ذاكرة_مؤقتة_كلي_كوماندس_كمد_ذاكرة_مؤقتة_ذاكرة_مؤقتة_ملف": "jupyter_cache.cli.commands.cmd_cache.cache_file",
    "جوبيتير_ذاكرة_مؤقتة_كلي_وتيلس_سيتوب_لوجير": "jupyter_cache.cli.utils.setup_logger",
    "جوبيتير_ذاكرة_مؤقتة_كلي_وتيلس_كليك_سجل_هاندلير": "jupyter_cache.cli.utils.ClickLogHandler",
    "جوبيتير_ذاكرة_مؤقتة_كلي_وتيلس_كليك_سجل_هاندلير_يميت": "jupyter_cache.cli.utils.ClickLogHandler.emit",
    "جوبيتير_ذاكرة_مؤقتة_وتيلس_إلى_ريلاتيف_باثس": "jupyter_cache.utils.to_relative_paths",
    "جوبيتير_ذاكرة_مؤقتة_وتيلس_تيمير": "jupyter_cache.utils.Timer",
    "جوبيتير_ذاكرة_مؤقتة_وتيلس_تيمير_ريسيت": "jupyter_cache.utils.Timer.reset",
    "جوبيتير_ذاكرة_مؤقتة_وتيلس_تيمير_قسّم": "jupyter_cache.utils.Timer.split",
    "جوبيتير_ذاكرة_مؤقتة_وتيلس_جدولة_بروجيكت_ريكوردس": "jupyter_cache.utils.tabulate_project_records",
    "جوبيتير_ذاكرة_مؤقتة_وتيلس_جدولة_ذاكرة_مؤقتة_ريكوردس": "jupyter_cache.utils.tabulate_cache_records",
    "جوبيتير_ذاكرة_مؤقتة_وتيلس_شورتين_مسار": "jupyter_cache.utils.shorten_path",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_أساس_جوبيتير_يكسيكوتور_مجرد": "jupyter_cache.executors.base.JupyterExecutorAbstract",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_أساس_جوبيتير_يكسيكوتور_مجرد_جلب_ريكوردس": "jupyter_cache.executors.base.JupyterExecutorAbstract.get_records",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_أساس_جوبيتير_يكسيكوتور_مجرد_شغّل_اند_ذاكرة_مؤقتة": "jupyter_cache.executors.base.JupyterExecutorAbstract.run_and_cache",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_أساس_حمّل_يكسيكوتور": "jupyter_cache.executors.base.load_executor",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_أساس_قائمة_يكسيكوتورس": "jupyter_cache.executors.base.list_executors",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_أساس_يكسيكوتور_شغّل_نتيجة": "jupyter_cache.executors.base.ExecutorRunResult",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_أساس_يكسيكوتور_شغّل_نتيجة_اس_جسون": "jupyter_cache.executors.base.ExecutorRunResult.as_json",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_أساس_يكسيكوتور_شغّل_نتيجة_كل": "jupyter_cache.executors.base.ExecutorRunResult.all",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_أساس_يكسيكوتيون_خطأ": "jupyter_cache.executors.base.ExecutionError",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_بروسيس_بيانات": "jupyter_cache.executors.basic.ProcessData",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_جوبيتير_يكسيكوتور_تيمب_سيريال": "jupyter_cache.executors.basic.JupyterExecutorTempSerial",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_جوبيتير_يكسيكوتور_تيمب_مبروك": "jupyter_cache.executors.basic.JupyterExecutorTempMproc",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_جوبيتير_يكسيكوتور_لوكال_سيريال": "jupyter_cache.executors.basic.JupyterExecutorLocalSerial",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_جوبيتير_يكسيكوتور_لوكال_سيريال_شغّل_اند_ذاكرة_مؤقتة": "jupyter_cache.executors.basic.JupyterExecutorLocalSerial.run_and_cache",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_جوبيتير_يكسيكوتور_لوكال_مبروك": "jupyter_cache.executors.basic.JupyterExecutorLocalMproc",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_جوبيتير_يكسيكوتور_لوكال_مبروك_شغّل_اند_ذاكرة_مؤقتة": "jupyter_cache.executors.basic.JupyterExecutorLocalMproc.run_and_cache",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_أساس": "jupyter_cache.executors.basic.ExecutionWorkerBase",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_أساس_سجل_معلومات": "jupyter_cache.executors.basic.ExecutionWorkerBase.log_info",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_أساس_يكسيكوت": "jupyter_cache.executors.basic.ExecutionWorkerBase.execute",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_تيمب_M_بروك": "jupyter_cache.executors.basic.ExecutionWorkerTempMProc",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_تيمب_M_بروك_سجل_معلومات": "jupyter_cache.executors.basic.ExecutionWorkerTempMProc.log_info",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_تيمب_M_بروك_يكسيكوت": "jupyter_cache.executors.basic.ExecutionWorkerTempMProc.execute",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_تيمب_سيريال": "jupyter_cache.executors.basic.ExecutionWorkerTempSerial",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_تيمب_سيريال_يكسيكوت": "jupyter_cache.executors.basic.ExecutionWorkerTempSerial.execute",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_لوكال_M_بروك": "jupyter_cache.executors.basic.ExecutionWorkerLocalMProc",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_لوكال_M_بروك_سجل_معلومات": "jupyter_cache.executors.basic.ExecutionWorkerLocalMProc.log_info",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_لوكال_M_بروك_يكسيكوت": "jupyter_cache.executors.basic.ExecutionWorkerLocalMProc.execute",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_لوكال_سيريال": "jupyter_cache.executors.basic.ExecutionWorkerLocalSerial",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_يكسيكوتيون_وركير_لوكال_سيريال_يكسيكوت": "jupyter_cache.executors.basic.ExecutionWorkerLocalSerial.execute",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_وتيلس_إنشاء_ذاكرة_مؤقتة_بوندل": "jupyter_cache.executors.utils.create_cache_bundle",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_وتيلس_انسخ_اسيتس": "jupyter_cache.executors.utils.copy_assets",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_وتيلس_سينجل_نب_يكسيكوتيون": "jupyter_cache.executors.utils.single_nb_execution",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_وتيلس_يكسيكوتيون_نتيجة": "jupyter_cache.executors.utils.ExecutionResult",
    "جوبيتير_ذاكرة_مؤقتة_ينتري_بوينتس_جلب_ينتري_بوينت": "jupyter_cache.entry_points.get_entry_point",
    "جوبيتير_ذاكرة_مؤقتة_ينتري_بوينتس_قائمة_جمّع_ناميس": "jupyter_cache.entry_points.list_group_names",
}

JUPYTER_CACHE_CONSTS = {
    "جوبيتير_ذاكرة_مؤقتة_أساس_NB_فيرسيون": "jupyter_cache.base.NB_VERSION",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_دب_DB_NAME": "jupyter_cache.cache.db.DB_NAME",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_CACHE_LIMIT_KEY": "jupyter_cache.cache.main.CACHE_LIMIT_KEY",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_NB_فيرسيون": "jupyter_cache.cache.main.NB_VERSION",
    "جوبيتير_ذاكرة_مؤقتة_ذاكرة_مؤقتة_مين_افتراضي_CACHE_LIMIT": "jupyter_cache.cache.main.DEFAULT_CACHE_LIMIT",
    "جوبيتير_ذاكرة_مؤقتة_ريديرس_ENTRY_POINT_GROUP_ريدير": "jupyter_cache.readers.ENTRY_POINT_GROUP_READER",
    "جوبيتير_ذاكرة_مؤقتة_كلي_TYPE_تشيكينج": "jupyter_cache.cli.TYPE_CHECKING",
    "جوبيتير_ذاكرة_مؤقتة_كلي_خيارات_ENTRY_POINT_GROUP_EXEC": "jupyter_cache.cli.options.ENTRY_POINT_GROUP_EXEC",
    "جوبيتير_ذاكرة_مؤقتة_وتيلس_TYPE_تشيكينج": "jupyter_cache.utils.TYPE_CHECKING",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_أساس_ENTRY_POINT_GROUP_EXEC": "jupyter_cache.executors.base.ENTRY_POINT_GROUP_EXEC",
    "جوبيتير_ذاكرة_مؤقتة_يكسيكوتورس_باسيك_ريبورت_LEVEL": "jupyter_cache.executors.basic.REPORT_LEVEL",
    "جوبيتير_ذاكرة_مؤقتة_ينتري_بوينتس_ENTRY_POINT_GROUP_EXEC": "jupyter_cache.entry_points.ENTRY_POINT_GROUP_EXEC",
    "جوبيتير_ذاكرة_مؤقتة_ينتري_بوينتس_ENTRY_POINT_GROUP_ريدير": "jupyter_cache.entry_points.ENTRY_POINT_GROUP_READER",
}

IMPORT_MODULES = ['jupyter_cache', 'jupyter_cache.base', 'jupyter_cache.cache.db', 'jupyter_cache.cache.main', 'jupyter_cache.cli', 'jupyter_cache.cli.commands.cmd_cache', 'jupyter_cache.cli.options', 'jupyter_cache.cli.utils', 'jupyter_cache.entry_points', 'jupyter_cache.executors.base', 'jupyter_cache.executors.basic', 'jupyter_cache.executors.utils', 'jupyter_cache.readers', 'jupyter_cache.utils']
IMPORT_CHECK = r"(?<![\w.])(?:jupyter_cache)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

JUPYTER_CACHE_HELP = [
    "# jupyter_cache - مكتبة jupyter_cache للغة APL",
]

_JUPYTER_CACHE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _jupyter_cache_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in JUPYTER_CACHE_CONSTS:
        return JUPYTER_CACHE_CONSTS[word]
    if word in JUPYTER_CACHE_FUNCS:
        return JUPYTER_CACHE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def JUPYTER_CACHE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _JUPYTER_CACHE_TOKEN.sub(_jupyter_cache_replace, text)
