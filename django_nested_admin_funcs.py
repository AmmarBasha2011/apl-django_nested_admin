"""مولّد تلقائياً — مكتبة django_nested_admin لـ APL.

مكتبة nested_admin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية nested_admin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DJANGO_NESTED_ADMIN_FUNCS = {
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_جسون_يلس_قائمة_تاج": "nested_admin.templatetags.nested_admin.json_else_list_tag",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_جسون_ينكود": "nested_admin.templatetags.nested_admin.json_encode",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_جلب_ساف_اوتوكومبليت_لوكوب_فيلدس_جينيريك": "nested_admin.templatetags.nested_admin.get_safe_autocomplete_lookup_fields_generic",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_جلب_ساف_اوتوكومبليت_لوكوب_فيلدس_فك": "nested_admin.templatetags.nested_admin.get_safe_autocomplete_lookup_fields_fk",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_جلب_ساف_اوتوكومبليت_لوكوب_فيلدس_م_2_م": "nested_admin.templatetags.nested_admin.get_safe_autocomplete_lookup_fields_m2m",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_جلب_ساف_ريلاتيد_لوكوب_فيلدس_جينيريك": "nested_admin.templatetags.nested_admin.get_safe_related_lookup_fields_generic",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_جلب_ساف_ريلاتيد_لوكوب_فيلدس_فك": "nested_admin.templatetags.nested_admin.get_safe_related_lookup_fields_fk",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_جلب_ساف_ريلاتيد_لوكوب_فيلدس_م_2_م": "nested_admin.templatetags.nested_admin.get_safe_related_lookup_fields_m2m",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_دجانجو_فيرسيون_جت": "nested_admin.templatetags.nested_admin.django_version_gt",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_دجانجو_فيرسيون_جت_2": "nested_admin.templatetags.nested_admin.django_version_gte",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_دجانجو_فيرسيون_لت": "nested_admin.templatetags.nested_admin.django_version_lt",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_دجانجو_فيرسيون_لت_2": "nested_admin.templatetags.nested_admin.django_version_lte",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_ستريب_بارينت_اسم": "nested_admin.templatetags.nested_admin.strip_parent_name",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_سيل_عدد": "nested_admin.templatetags.nested_admin.cell_count",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_فورم_فهرس": "nested_admin.templatetags.nested_admin.form_index",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_فورمسيتسورت": "nested_admin.templatetags.nested_admin.formsetsort",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_نص_إلى_فيرسيون": "nested_admin.templatetags.nested_admin.str_to_version",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_يف_شرط_نود": "nested_admin.templatetags.nested_admin.IfConditionNode",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_يف_شرط_نود_ريندير": "nested_admin.templatetags.nested_admin.IfConditionNode.render",
    "نيستيد_ادمين_تيمبلاتيتاجس_نيستيد_ادمين_يفينلينيكلاسيس": "nested_admin.templatetags.nested_admin.ifinlineclasses",
    "نيستيد_ادمين_عروض_سيرفير_بيانات_جس": "nested_admin.views.server_data_js",
    "نيستيد_ادمين_فورمس_سورتابل_هيدين_ميكسين": "nested_admin.forms.SortableHiddenMixin",
    "نيستيد_ادمين_فورمس_سورتابل_هيدين_ميكسين_فورمفيلد_فور_دبفيلد": "nested_admin.forms.SortableHiddenMixin.formfield_for_dbfield",
    "نيستيد_ادمين_كومبات_سيكليك_ديبيندينسي_خطأ": "nested_admin.compat.CyclicDependencyError",
    "نيستيد_ادمين_كومبات_ورديريد_ضبط": "nested_admin.compat.OrderedSet",
    "نيستيد_ادمين_كومبات_ينسور_ميرج_ساف_ميديا": "nested_admin.compat.ensure_merge_safe_media",
    "نيستيد_ادمين_يكسيبتيونس_نيستيد_ادمين_بيندينج_ديبريكاتيون_وارنينج": "nested_admin.exceptions.NestedAdminPendingDeprecationWarning",
}

DJANGO_NESTED_ADMIN_CONSTS = {
}

IMPORT_MODULES = ['nested_admin', 'nested_admin.compat', 'nested_admin.exceptions', 'nested_admin.forms', 'nested_admin.templatetags.nested_admin', 'nested_admin.views']
IMPORT_CHECK = r"(?<![\w.])(?:nested_admin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DJANGO_NESTED_ADMIN_HELP = [
    "# django_nested_admin - مكتبة nested_admin للغة APL",
]

_DJANGO_NESTED_ADMIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _django_nested_admin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DJANGO_NESTED_ADMIN_CONSTS:
        return DJANGO_NESTED_ADMIN_CONSTS[word]
    if word in DJANGO_NESTED_ADMIN_FUNCS:
        return DJANGO_NESTED_ADMIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DJANGO_NESTED_ADMIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DJANGO_NESTED_ADMIN_TOKEN.sub(_django_nested_admin_replace, text)
