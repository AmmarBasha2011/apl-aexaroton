Last updated: 2026-12-24

# مكتبة aexaroton للغة APL

مكتبة aexaroton للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aexaroton`.

## التثبيت

```
عمار مكتبة تحميل aexaroton
```

أو من داخل مشروعك:

```apl
استورد aexaroton
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aexaroton`، فلازم تكون متسطبة:

```
pip install aexaroton
```

## الكلمات اللي بتضيفها

**69 عنصراً عربياً** (الدوال: 67، الثوابت: 2).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ايكساروتون_أنواع_إعداد_ملف_بيانات` | `aexaroton.types.ConfigFileData` | دالة |
| `ايكساروتون_أنواع_إعداد_ملف_نوع` | `aexaroton.types.ConfigFileType` | دالة |
| `ايكساروتون_أنواع_اكاونت_بيانات` | `aexaroton.types.AccountData` | دالة |
| `ايكساروتون_أنواع_رام_بيانات` | `aexaroton.types.RamData` | دالة |
| `ايكساروتون_أنواع_سيرفير_بلير_بيانات` | `aexaroton.types.ServerPlayerData` | دالة |
| `ايكساروتون_أنواع_سيرفير_بيانات` | `aexaroton.types.ServerData` | دالة |
| `ايكساروتون_أنواع_سيرفير_ستاتوس` | `aexaroton.types.ServerStatus` | دالة |
| `ايكساروتون_أنواع_سيرفير_سوفتوار_بيانات` | `aexaroton.types.ServerSoftwareData` | دالة |
| `ايكساروتون_أنواع_كريديت_بول_بيانات` | `aexaroton.types.CreditPoolData` | دالة |
| `ايكساروتون_أنواع_كريديت_بول_ميمبير_بيانات` | `aexaroton.types.CreditPoolMemberData` | دالة |
| `ايكساروتون_أنواع_كوماند_بيانات` | `aexaroton.types.CommandData` | دالة |
| `ايكساروتون_أنواع_لوجس_بيانات` | `aexaroton.types.LogsData` | دالة |
| `ايكساروتون_أنواع_لوجس_شار_بيانات` | `aexaroton.types.LogsShareData` | دالة |
| `ايكساروتون_أنواع_ملف_معلومات_بيانات` | `aexaroton.types.FileInfoData` | دالة |
| `ايكساروتون_أنواع_موتد_بيانات` | `aexaroton.types.MotdData` | دالة |
| `ايكساروتون_أنواع_يكساروتون_ريسبونس` | `aexaroton.types.ExarotonResponse` | دالة |
| `ايكساروتون_سوكيت_أنواع_تيك_تدفق_نوع` | `aexaroton.socket_types.TickStreamType` | دالة |
| `ايكساروتون_سوكيت_أنواع_ديسكونيكتيد_ميساج` | `aexaroton.socket_types.DisconnectedMessage` | دالة |
| `ايكساروتون_سوكيت_أنواع_ريدي_ميساج` | `aexaroton.socket_types.ReadyMessage` | دالة |
| `ايكساروتون_سوكيت_أنواع_سوكيت_ميساج` | `aexaroton.socket_types.SocketMessage` | دالة |
| `ايكساروتون_سوكيت_أنواع_سيرفير_ستاتوس_ميساج` | `aexaroton.socket_types.ServerStatusMessage` | دالة |
| `ايكساروتون_سوكيت_أنواع_كونسول_تدفق_نوع` | `aexaroton.socket_types.ConsoleStreamType` | دالة |
| `ايكساروتون_سوكيت_أنواع_كونيكتيد_ميساج` | `aexaroton.socket_types.ConnectedMessage` | دالة |
| `ايكساروتون_سوكيت_أنواع_كيب_اليف_ميساج` | `aexaroton.socket_types.KeepAliveMessage` | دالة |
| `ايكساروتون_سوكيت_أنواع_ميساج_نوع` | `aexaroton.socket_types.MessageType` | دالة |
| `ايكساروتون_سوكيت_أنواع_هيب_تدفق_نوع` | `aexaroton.socket_types.HeapStreamType` | دالة |
| `ايكساروتون_سيرفير_سيرفير` | `aexaroton.server.Server` | دالة |
| `ايكساروتون_سيرفير_سيرفير_أضف_إلى_بلير_قائمة` | `aexaroton.server.Server.add_to_player_list` | دالة |
| `ايكساروتون_سيرفير_سيرفير_إنشاء_سوكيت` | `aexaroton.server.Server.create_socket` | دالة |
| `ايكساروتون_سيرفير_سيرفير_إيقاف` | `aexaroton.server.Server.stop` | دالة |
| `ايكساروتون_سيرفير_سيرفير_احذف_فروم_بلير_قائمة` | `aexaroton.server.Server.remove_from_player_list` | دالة |
| `ايكساروتون_سيرفير_سيرفير_احذف_ملف` | `aexaroton.server.Server.delete_file` | دالة |
| `ايكساروتون_سيرفير_سيرفير_بدء` | `aexaroton.server.Server.start` | دالة |
| `ايكساروتون_سيرفير_سيرفير_جلب_إعداد_ملف` | `aexaroton.server.Server.get_config_file` | دالة |
| `ايكساروتون_سيرفير_سيرفير_جلب_بلير_قائمة` | `aexaroton.server.Server.get_player_list` | دالة |
| `ايكساروتون_سيرفير_سيرفير_جلب_بلير_ليستس` | `aexaroton.server.Server.get_player_lists` | دالة |
| `ايكساروتون_سيرفير_سيرفير_جلب_رام` | `aexaroton.server.Server.get_ram` | دالة |
| `ايكساروتون_سيرفير_سيرفير_جلب_لوجس` | `aexaroton.server.Server.get_logs` | دالة |
| `ايكساروتون_سيرفير_سيرفير_جلب_ملف_بيانات` | `aexaroton.server.Server.get_file_data` | دالة |
| `ايكساروتون_سيرفير_سيرفير_جلب_ملف_معلومات` | `aexaroton.server.Server.get_file_info` | دالة |
| `ايكساروتون_سيرفير_سيرفير_ريستارت` | `aexaroton.server.Server.restart` | دالة |
| `ايكساروتون_سيرفير_سيرفير_شار_لوجس` | `aexaroton.server.Server.share_logs` | دالة |
| `ايكساروتون_سيرفير_سيرفير_ضبط_إعداد_ملف` | `aexaroton.server.Server.set_config_file` | دالة |
| `ايكساروتون_سيرفير_سيرفير_ضبط_رام` | `aexaroton.server.Server.set_ram` | دالة |
| `ايكساروتون_سيرفير_سيرفير_ضبط_ملف_بيانات` | `aexaroton.server.Server.set_file_data` | دالة |
| `ايكساروتون_سيرفير_سيرفير_ضبط_موتد` | `aexaroton.server.Server.set_motd` | دالة |
| `ايكساروتون_سيرفير_سيرفير_كوماند` | `aexaroton.server.Server.command` | دالة |
| `ايكساروتون_كلينت_كلينت` | `aexaroton.client.Client` | دالة |
| `ايكساروتون_كلينت_كلينت_أغلق` | `aexaroton.client.Client.close` | دالة |
| `ايكساروتون_كلينت_كلينت_جلب_اكاونت` | `aexaroton.client.Client.get_account` | دالة |
| `ايكساروتون_كلينت_كلينت_جلب_سيرفير` | `aexaroton.client.Client.get_server` | دالة |
| `ايكساروتون_كلينت_كلينت_جلب_سيرفيرس` | `aexaroton.client.Client.get_servers` | دالة |
| `ايكساروتون_كلينت_كلينت_جلب_كريديت_بول` | `aexaroton.client.Client.get_credit_pool` | دالة |
| `ايكساروتون_كلينت_كلينت_جلب_كريديت_بول_سيرفيرس` | `aexaroton.client.Client.get_credit_pool_servers` | دالة |
| `ايكساروتون_كلينت_كلينت_جلب_كريديت_بول_ميمبيرس` | `aexaroton.client.Client.get_credit_pool_members` | دالة |
| `ايكساروتون_كلينت_كلينت_جلب_كريديت_بولس` | `aexaroton.client.Client.get_credit_pools` | دالة |
| `ايكساروتون_كلينت_كلينت_فروم_توكين` | `aexaroton.client.Client.from_token` | دالة |
| `ايكساروتون_ويبسوكيت_كونسول_ليستينير` | `aexaroton.websocket.ConsoleListener` | دالة |
| `ايكساروتون_ويبسوكيت_كونسول_ليستينير_بروسيس_سطر` | `aexaroton.websocket.ConsoleListener.process_line` | دالة |
| `ايكساروتون_ويبسوكيت_كونسول_ليستينير_سيند_كوماند` | `aexaroton.websocket.ConsoleListener.send_command` | دالة |
| `ايكساروتون_ويبسوكيت_ويب_سوكيت` | `aexaroton.websocket.WebSocket` | دالة |
| `ايكساروتون_ويبسوكيت_ويب_سوكيت_أغلق` | `aexaroton.websocket.WebSocket.close` | دالة |
| `ايكساروتون_ويبسوكيت_ويب_سوكيت_ريجيستير_كونسول_ليستينير` | `aexaroton.websocket.WebSocket.register_console_listener` | دالة |
| `ايكساروتون_ويبسوكيت_ويب_سوكيت_ريجيستير_ليستينير` | `aexaroton.websocket.WebSocket.register_listener` | دالة |
| `ايكساروتون_ويبسوكيت_ويب_سوكيت_كونيكت` | `aexaroton.websocket.WebSocket.connect` | دالة |
| `ايكساروتون_ويبسوكيت_ويب_سوكيت_ونريجيستير_كونسول_ليستينير` | `aexaroton.websocket.WebSocket.unregister_console_listener` | دالة |
| `ايكساروتون_يرورس_يكساروتون_خطأ` | `aexaroton.errors.ExarotonError` | دالة |
| `ايكساروتون_سيرفير_TYPE_تشيكينج` | `aexaroton.server.TYPE_CHECKING` | ثابت |
| `ايكساروتون_ويبسوكيت_TYPE_تشيكينج` | `aexaroton.websocket.TYPE_CHECKING` | ثابت |
