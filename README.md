Last updated: 2026-12-07

# مكتبة pyrabbit للغة APL

مكتبة pyrabbit للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyrabbit`.

## التثبيت

```
عمار مكتبة تحميل pyrabbit
```

أو من داخل مشروعك:

```apl
استورد pyrabbit
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyrabbit`، فلازم تكون متسطبة:

```
pip install pyrabbit
```

## الكلمات اللي بتضيفها

**53 عنصراً عربياً** (الدوال: 53، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيرابيت_ابي_API_خطأ` | `pyrabbit.api.APIError` | دالة |
| `بيرابيت_ابي_بيرميسيون_خطأ` | `pyrabbit.api.PermissionError` | دالة |
| `بيرابيت_ابي_كلينت` | `pyrabbit.api.Client` | دالة |
| `بيرابيت_ابي_كلينت_إنشاء_بيندينج` | `pyrabbit.api.Client.create_binding` | دالة |
| `بيرابيت_ابي_كلينت_إنشاء_فهوست` | `pyrabbit.api.Client.create_vhost` | دالة |
| `بيرابيت_ابي_كلينت_إنشاء_كويوي` | `pyrabbit.api.Client.create_queue` | دالة |
| `بيرابيت_ابي_كلينت_إنشاء_وسير` | `pyrabbit.api.Client.create_user` | دالة |
| `بيرابيت_ابي_كلينت_إنشاء_يكستشانج` | `pyrabbit.api.Client.create_exchange` | دالة |
| `بيرابيت_ابي_كلينت_احذف_بيرميسيون` | `pyrabbit.api.Client.delete_permission` | دالة |
| `بيرابيت_ابي_كلينت_احذف_بيندينج` | `pyrabbit.api.Client.delete_binding` | دالة |
| `بيرابيت_ابي_كلينت_احذف_فهوست` | `pyrabbit.api.Client.delete_vhost` | دالة |
| `بيرابيت_ابي_كلينت_احذف_كونيكتيون` | `pyrabbit.api.Client.delete_connection` | دالة |
| `بيرابيت_ابي_كلينت_احذف_كويوي` | `pyrabbit.api.Client.delete_queue` | دالة |
| `بيرابيت_ابي_كلينت_احذف_وسير` | `pyrabbit.api.Client.delete_user` | دالة |
| `بيرابيت_ابي_كلينت_احذف_يكستشانج` | `pyrabbit.api.Client.delete_exchange` | دالة |
| `بيرابيت_ابي_كلينت_بوبليش` | `pyrabbit.api.Client.publish` | دالة |
| `بيرابيت_ابي_كلينت_بورج_كويوي` | `pyrabbit.api.Client.purge_queue` | دالة |
| `بيرابيت_ابي_كلينت_بورج_كويويس` | `pyrabbit.api.Client.purge_queues` | دالة |
| `بيرابيت_ابي_كلينت_جلب_بيرميسيون` | `pyrabbit.api.Client.get_permission` | دالة |
| `بيرابيت_ابي_كلينت_جلب_بيرميسيونس` | `pyrabbit.api.Client.get_permissions` | دالة |
| `بيرابيت_ابي_كلينت_جلب_بيندينجس` | `pyrabbit.api.Client.get_bindings` | دالة |
| `بيرابيت_ابي_كلينت_جلب_بيندينجس_إلى_يكستشانج` | `pyrabbit.api.Client.get_bindings_to_exchange` | دالة |
| `بيرابيت_ابي_كلينت_جلب_بيندينجس_بيتوين_يكستش_اند_كويوي` | `pyrabbit.api.Client.get_bindings_between_exch_and_queue` | دالة |
| `بيرابيت_ابي_كلينت_جلب_بيندينجس_فروم_يكستشانج` | `pyrabbit.api.Client.get_bindings_from_exchange` | دالة |
| `بيرابيت_ابي_كلينت_جلب_تشانيل` | `pyrabbit.api.Client.get_channel` | دالة |
| `بيرابيت_ابي_كلينت_جلب_تشانيلس` | `pyrabbit.api.Client.get_channels` | دالة |
| `بيرابيت_ابي_كلينت_جلب_فهوست` | `pyrabbit.api.Client.get_vhost` | دالة |
| `بيرابيت_ابي_كلينت_جلب_فهوست_بيرميسيونس` | `pyrabbit.api.Client.get_vhost_permissions` | دالة |
| `بيرابيت_ابي_كلينت_جلب_فهوست_ناميس` | `pyrabbit.api.Client.get_vhost_names` | دالة |
| `بيرابيت_ابي_كلينت_جلب_كل_فهوستس` | `pyrabbit.api.Client.get_all_vhosts` | دالة |
| `بيرابيت_ابي_كلينت_جلب_كونيكتيون` | `pyrabbit.api.Client.get_connection` | دالة |
| `بيرابيت_ابي_كلينت_جلب_كونيكتيونس` | `pyrabbit.api.Client.get_connections` | دالة |
| `بيرابيت_ابي_كلينت_جلب_كويوي` | `pyrabbit.api.Client.get_queue` | دالة |
| `بيرابيت_ابي_كلينت_جلب_كويوي_بيندينجس` | `pyrabbit.api.Client.get_queue_bindings` | دالة |
| `بيرابيت_ابي_كلينت_جلب_كويوي_ديبث` | `pyrabbit.api.Client.get_queue_depth` | دالة |
| `بيرابيت_ابي_كلينت_جلب_كويوي_ديبثس` | `pyrabbit.api.Client.get_queue_depths` | دالة |
| `بيرابيت_ابي_كلينت_جلب_كويويس` | `pyrabbit.api.Client.get_queues` | دالة |
| `بيرابيت_ابي_كلينت_جلب_ميساجيس` | `pyrabbit.api.Client.get_messages` | دالة |
| `بيرابيت_ابي_كلينت_جلب_نوديس` | `pyrabbit.api.Client.get_nodes` | دالة |
| `بيرابيت_ابي_كلينت_جلب_وسير_بيرميسيونس` | `pyrabbit.api.Client.get_user_permissions` | دالة |
| `بيرابيت_ابي_كلينت_جلب_وسيرس` | `pyrabbit.api.Client.get_users` | دالة |
| `بيرابيت_ابي_كلينت_جلب_وفيرفيو` | `pyrabbit.api.Client.get_overview` | دالة |
| `بيرابيت_ابي_كلينت_جلب_وهومي` | `pyrabbit.api.Client.get_whoami` | دالة |
| `بيرابيت_ابي_كلينت_جلب_يكستشانج` | `pyrabbit.api.Client.get_exchange` | دالة |
| `بيرابيت_ابي_كلينت_جلب_يكستشانجيس` | `pyrabbit.api.Client.get_exchanges` | دالة |
| `بيرابيت_ابي_كلينت_ضبط_فهوست_بيرميسيونس` | `pyrabbit.api.Client.set_vhost_permissions` | دالة |
| `بيرابيت_ابي_كلينت_هل_اليف` | `pyrabbit.api.Client.is_alive` | دالة |
| `بيرابيت_ابي_نيدس_ادمين_بريفس` | `pyrabbit.api.needs_admin_privs` | دالة |
| `بيرابيت_هتب_HTTP_خطأ` | `pyrabbit.http.HTTPError` | دالة |
| `بيرابيت_هتب_HTTP_كلينت` | `pyrabbit.http.HTTPClient` | دالة |
| `بيرابيت_هتب_HTTP_كلينت_دو_استدعاء` | `pyrabbit.http.HTTPClient.do_call` | دالة |
| `بيرابيت_هتب_HTTP_كلينت_ديكود_جسون_كونتينت` | `pyrabbit.http.HTTPClient.decode_json_content` | دالة |
| `بيرابيت_هتب_نيتورك_خطأ` | `pyrabbit.http.NetworkError` | دالة |
