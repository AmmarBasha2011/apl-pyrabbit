"""مولّد تلقائياً — مكتبة pyrabbit لـ APL.

مكتبة pyrabbit للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyrabbit، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYRABBIT_FUNCS = {
    "بيرابيت_ابي_API_خطأ": "pyrabbit.api.APIError",
    "بيرابيت_ابي_بيرميسيون_خطأ": "pyrabbit.api.PermissionError",
    "بيرابيت_ابي_كلينت": "pyrabbit.api.Client",
    "بيرابيت_ابي_كلينت_إنشاء_بيندينج": "pyrabbit.api.Client.create_binding",
    "بيرابيت_ابي_كلينت_إنشاء_فهوست": "pyrabbit.api.Client.create_vhost",
    "بيرابيت_ابي_كلينت_إنشاء_كويوي": "pyrabbit.api.Client.create_queue",
    "بيرابيت_ابي_كلينت_إنشاء_وسير": "pyrabbit.api.Client.create_user",
    "بيرابيت_ابي_كلينت_إنشاء_يكستشانج": "pyrabbit.api.Client.create_exchange",
    "بيرابيت_ابي_كلينت_احذف_بيرميسيون": "pyrabbit.api.Client.delete_permission",
    "بيرابيت_ابي_كلينت_احذف_بيندينج": "pyrabbit.api.Client.delete_binding",
    "بيرابيت_ابي_كلينت_احذف_فهوست": "pyrabbit.api.Client.delete_vhost",
    "بيرابيت_ابي_كلينت_احذف_كونيكتيون": "pyrabbit.api.Client.delete_connection",
    "بيرابيت_ابي_كلينت_احذف_كويوي": "pyrabbit.api.Client.delete_queue",
    "بيرابيت_ابي_كلينت_احذف_وسير": "pyrabbit.api.Client.delete_user",
    "بيرابيت_ابي_كلينت_احذف_يكستشانج": "pyrabbit.api.Client.delete_exchange",
    "بيرابيت_ابي_كلينت_بوبليش": "pyrabbit.api.Client.publish",
    "بيرابيت_ابي_كلينت_بورج_كويوي": "pyrabbit.api.Client.purge_queue",
    "بيرابيت_ابي_كلينت_بورج_كويويس": "pyrabbit.api.Client.purge_queues",
    "بيرابيت_ابي_كلينت_جلب_بيرميسيون": "pyrabbit.api.Client.get_permission",
    "بيرابيت_ابي_كلينت_جلب_بيرميسيونس": "pyrabbit.api.Client.get_permissions",
    "بيرابيت_ابي_كلينت_جلب_بيندينجس": "pyrabbit.api.Client.get_bindings",
    "بيرابيت_ابي_كلينت_جلب_بيندينجس_إلى_يكستشانج": "pyrabbit.api.Client.get_bindings_to_exchange",
    "بيرابيت_ابي_كلينت_جلب_بيندينجس_بيتوين_يكستش_اند_كويوي": "pyrabbit.api.Client.get_bindings_between_exch_and_queue",
    "بيرابيت_ابي_كلينت_جلب_بيندينجس_فروم_يكستشانج": "pyrabbit.api.Client.get_bindings_from_exchange",
    "بيرابيت_ابي_كلينت_جلب_تشانيل": "pyrabbit.api.Client.get_channel",
    "بيرابيت_ابي_كلينت_جلب_تشانيلس": "pyrabbit.api.Client.get_channels",
    "بيرابيت_ابي_كلينت_جلب_فهوست": "pyrabbit.api.Client.get_vhost",
    "بيرابيت_ابي_كلينت_جلب_فهوست_بيرميسيونس": "pyrabbit.api.Client.get_vhost_permissions",
    "بيرابيت_ابي_كلينت_جلب_فهوست_ناميس": "pyrabbit.api.Client.get_vhost_names",
    "بيرابيت_ابي_كلينت_جلب_كل_فهوستس": "pyrabbit.api.Client.get_all_vhosts",
    "بيرابيت_ابي_كلينت_جلب_كونيكتيون": "pyrabbit.api.Client.get_connection",
    "بيرابيت_ابي_كلينت_جلب_كونيكتيونس": "pyrabbit.api.Client.get_connections",
    "بيرابيت_ابي_كلينت_جلب_كويوي": "pyrabbit.api.Client.get_queue",
    "بيرابيت_ابي_كلينت_جلب_كويوي_بيندينجس": "pyrabbit.api.Client.get_queue_bindings",
    "بيرابيت_ابي_كلينت_جلب_كويوي_ديبث": "pyrabbit.api.Client.get_queue_depth",
    "بيرابيت_ابي_كلينت_جلب_كويوي_ديبثس": "pyrabbit.api.Client.get_queue_depths",
    "بيرابيت_ابي_كلينت_جلب_كويويس": "pyrabbit.api.Client.get_queues",
    "بيرابيت_ابي_كلينت_جلب_ميساجيس": "pyrabbit.api.Client.get_messages",
    "بيرابيت_ابي_كلينت_جلب_نوديس": "pyrabbit.api.Client.get_nodes",
    "بيرابيت_ابي_كلينت_جلب_وسير_بيرميسيونس": "pyrabbit.api.Client.get_user_permissions",
    "بيرابيت_ابي_كلينت_جلب_وسيرس": "pyrabbit.api.Client.get_users",
    "بيرابيت_ابي_كلينت_جلب_وفيرفيو": "pyrabbit.api.Client.get_overview",
    "بيرابيت_ابي_كلينت_جلب_وهومي": "pyrabbit.api.Client.get_whoami",
    "بيرابيت_ابي_كلينت_جلب_يكستشانج": "pyrabbit.api.Client.get_exchange",
    "بيرابيت_ابي_كلينت_جلب_يكستشانجيس": "pyrabbit.api.Client.get_exchanges",
    "بيرابيت_ابي_كلينت_ضبط_فهوست_بيرميسيونس": "pyrabbit.api.Client.set_vhost_permissions",
    "بيرابيت_ابي_كلينت_هل_اليف": "pyrabbit.api.Client.is_alive",
    "بيرابيت_ابي_نيدس_ادمين_بريفس": "pyrabbit.api.needs_admin_privs",
    "بيرابيت_هتب_HTTP_خطأ": "pyrabbit.http.HTTPError",
    "بيرابيت_هتب_HTTP_كلينت": "pyrabbit.http.HTTPClient",
    "بيرابيت_هتب_HTTP_كلينت_دو_استدعاء": "pyrabbit.http.HTTPClient.do_call",
    "بيرابيت_هتب_HTTP_كلينت_ديكود_جسون_كونتينت": "pyrabbit.http.HTTPClient.decode_json_content",
    "بيرابيت_هتب_نيتورك_خطأ": "pyrabbit.http.NetworkError",
}

PYRABBIT_CONSTS = {
}

IMPORT_MODULES = ['pyrabbit', 'pyrabbit.api', 'pyrabbit.http']
IMPORT_CHECK = r"(?<![\w.])(?:pyrabbit)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYRABBIT_HELP = [
    "# pyrabbit - مكتبة pyrabbit للغة APL",
]

_PYRABBIT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyrabbit_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYRABBIT_CONSTS:
        return PYRABBIT_CONSTS[word]
    if word in PYRABBIT_FUNCS:
        return PYRABBIT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYRABBIT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYRABBIT_TOKEN.sub(_pyrabbit_replace, text)
