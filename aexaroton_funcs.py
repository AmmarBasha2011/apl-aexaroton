"""مولّد تلقائياً — مكتبة aexaroton لـ APL.

مكتبة aexaroton للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aexaroton، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

AEXAROTON_FUNCS = {
    "ايكساروتون_أنواع_إعداد_ملف_بيانات": "aexaroton.types.ConfigFileData",
    "ايكساروتون_أنواع_إعداد_ملف_نوع": "aexaroton.types.ConfigFileType",
    "ايكساروتون_أنواع_اكاونت_بيانات": "aexaroton.types.AccountData",
    "ايكساروتون_أنواع_رام_بيانات": "aexaroton.types.RamData",
    "ايكساروتون_أنواع_سيرفير_بلير_بيانات": "aexaroton.types.ServerPlayerData",
    "ايكساروتون_أنواع_سيرفير_بيانات": "aexaroton.types.ServerData",
    "ايكساروتون_أنواع_سيرفير_ستاتوس": "aexaroton.types.ServerStatus",
    "ايكساروتون_أنواع_سيرفير_سوفتوار_بيانات": "aexaroton.types.ServerSoftwareData",
    "ايكساروتون_أنواع_كريديت_بول_بيانات": "aexaroton.types.CreditPoolData",
    "ايكساروتون_أنواع_كريديت_بول_ميمبير_بيانات": "aexaroton.types.CreditPoolMemberData",
    "ايكساروتون_أنواع_كوماند_بيانات": "aexaroton.types.CommandData",
    "ايكساروتون_أنواع_لوجس_بيانات": "aexaroton.types.LogsData",
    "ايكساروتون_أنواع_لوجس_شار_بيانات": "aexaroton.types.LogsShareData",
    "ايكساروتون_أنواع_ملف_معلومات_بيانات": "aexaroton.types.FileInfoData",
    "ايكساروتون_أنواع_موتد_بيانات": "aexaroton.types.MotdData",
    "ايكساروتون_أنواع_يكساروتون_ريسبونس": "aexaroton.types.ExarotonResponse",
    "ايكساروتون_سوكيت_أنواع_تيك_تدفق_نوع": "aexaroton.socket_types.TickStreamType",
    "ايكساروتون_سوكيت_أنواع_ديسكونيكتيد_ميساج": "aexaroton.socket_types.DisconnectedMessage",
    "ايكساروتون_سوكيت_أنواع_ريدي_ميساج": "aexaroton.socket_types.ReadyMessage",
    "ايكساروتون_سوكيت_أنواع_سوكيت_ميساج": "aexaroton.socket_types.SocketMessage",
    "ايكساروتون_سوكيت_أنواع_سيرفير_ستاتوس_ميساج": "aexaroton.socket_types.ServerStatusMessage",
    "ايكساروتون_سوكيت_أنواع_كونسول_تدفق_نوع": "aexaroton.socket_types.ConsoleStreamType",
    "ايكساروتون_سوكيت_أنواع_كونيكتيد_ميساج": "aexaroton.socket_types.ConnectedMessage",
    "ايكساروتون_سوكيت_أنواع_كيب_اليف_ميساج": "aexaroton.socket_types.KeepAliveMessage",
    "ايكساروتون_سوكيت_أنواع_ميساج_نوع": "aexaroton.socket_types.MessageType",
    "ايكساروتون_سوكيت_أنواع_هيب_تدفق_نوع": "aexaroton.socket_types.HeapStreamType",
    "ايكساروتون_سيرفير_سيرفير": "aexaroton.server.Server",
    "ايكساروتون_سيرفير_سيرفير_أضف_إلى_بلير_قائمة": "aexaroton.server.Server.add_to_player_list",
    "ايكساروتون_سيرفير_سيرفير_إنشاء_سوكيت": "aexaroton.server.Server.create_socket",
    "ايكساروتون_سيرفير_سيرفير_إيقاف": "aexaroton.server.Server.stop",
    "ايكساروتون_سيرفير_سيرفير_احذف_فروم_بلير_قائمة": "aexaroton.server.Server.remove_from_player_list",
    "ايكساروتون_سيرفير_سيرفير_احذف_ملف": "aexaroton.server.Server.delete_file",
    "ايكساروتون_سيرفير_سيرفير_بدء": "aexaroton.server.Server.start",
    "ايكساروتون_سيرفير_سيرفير_جلب_إعداد_ملف": "aexaroton.server.Server.get_config_file",
    "ايكساروتون_سيرفير_سيرفير_جلب_بلير_قائمة": "aexaroton.server.Server.get_player_list",
    "ايكساروتون_سيرفير_سيرفير_جلب_بلير_ليستس": "aexaroton.server.Server.get_player_lists",
    "ايكساروتون_سيرفير_سيرفير_جلب_رام": "aexaroton.server.Server.get_ram",
    "ايكساروتون_سيرفير_سيرفير_جلب_لوجس": "aexaroton.server.Server.get_logs",
    "ايكساروتون_سيرفير_سيرفير_جلب_ملف_بيانات": "aexaroton.server.Server.get_file_data",
    "ايكساروتون_سيرفير_سيرفير_جلب_ملف_معلومات": "aexaroton.server.Server.get_file_info",
    "ايكساروتون_سيرفير_سيرفير_ريستارت": "aexaroton.server.Server.restart",
    "ايكساروتون_سيرفير_سيرفير_شار_لوجس": "aexaroton.server.Server.share_logs",
    "ايكساروتون_سيرفير_سيرفير_ضبط_إعداد_ملف": "aexaroton.server.Server.set_config_file",
    "ايكساروتون_سيرفير_سيرفير_ضبط_رام": "aexaroton.server.Server.set_ram",
    "ايكساروتون_سيرفير_سيرفير_ضبط_ملف_بيانات": "aexaroton.server.Server.set_file_data",
    "ايكساروتون_سيرفير_سيرفير_ضبط_موتد": "aexaroton.server.Server.set_motd",
    "ايكساروتون_سيرفير_سيرفير_كوماند": "aexaroton.server.Server.command",
    "ايكساروتون_كلينت_كلينت": "aexaroton.client.Client",
    "ايكساروتون_كلينت_كلينت_أغلق": "aexaroton.client.Client.close",
    "ايكساروتون_كلينت_كلينت_جلب_اكاونت": "aexaroton.client.Client.get_account",
    "ايكساروتون_كلينت_كلينت_جلب_سيرفير": "aexaroton.client.Client.get_server",
    "ايكساروتون_كلينت_كلينت_جلب_سيرفيرس": "aexaroton.client.Client.get_servers",
    "ايكساروتون_كلينت_كلينت_جلب_كريديت_بول": "aexaroton.client.Client.get_credit_pool",
    "ايكساروتون_كلينت_كلينت_جلب_كريديت_بول_سيرفيرس": "aexaroton.client.Client.get_credit_pool_servers",
    "ايكساروتون_كلينت_كلينت_جلب_كريديت_بول_ميمبيرس": "aexaroton.client.Client.get_credit_pool_members",
    "ايكساروتون_كلينت_كلينت_جلب_كريديت_بولس": "aexaroton.client.Client.get_credit_pools",
    "ايكساروتون_كلينت_كلينت_فروم_توكين": "aexaroton.client.Client.from_token",
    "ايكساروتون_ويبسوكيت_كونسول_ليستينير": "aexaroton.websocket.ConsoleListener",
    "ايكساروتون_ويبسوكيت_كونسول_ليستينير_بروسيس_سطر": "aexaroton.websocket.ConsoleListener.process_line",
    "ايكساروتون_ويبسوكيت_كونسول_ليستينير_سيند_كوماند": "aexaroton.websocket.ConsoleListener.send_command",
    "ايكساروتون_ويبسوكيت_ويب_سوكيت": "aexaroton.websocket.WebSocket",
    "ايكساروتون_ويبسوكيت_ويب_سوكيت_أغلق": "aexaroton.websocket.WebSocket.close",
    "ايكساروتون_ويبسوكيت_ويب_سوكيت_ريجيستير_كونسول_ليستينير": "aexaroton.websocket.WebSocket.register_console_listener",
    "ايكساروتون_ويبسوكيت_ويب_سوكيت_ريجيستير_ليستينير": "aexaroton.websocket.WebSocket.register_listener",
    "ايكساروتون_ويبسوكيت_ويب_سوكيت_كونيكت": "aexaroton.websocket.WebSocket.connect",
    "ايكساروتون_ويبسوكيت_ويب_سوكيت_ونريجيستير_كونسول_ليستينير": "aexaroton.websocket.WebSocket.unregister_console_listener",
    "ايكساروتون_يرورس_يكساروتون_خطأ": "aexaroton.errors.ExarotonError",
}

AEXAROTON_CONSTS = {
    "ايكساروتون_سيرفير_TYPE_تشيكينج": "aexaroton.server.TYPE_CHECKING",
    "ايكساروتون_ويبسوكيت_TYPE_تشيكينج": "aexaroton.websocket.TYPE_CHECKING",
}

IMPORT_MODULES = ['aexaroton', 'aexaroton.client', 'aexaroton.errors', 'aexaroton.server', 'aexaroton.socket_types', 'aexaroton.types', 'aexaroton.websocket']
IMPORT_CHECK = r"(?<![\w.])(?:aexaroton)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

AEXAROTON_HELP = [
    "# aexaroton - مكتبة aexaroton للغة APL",
]

_AEXAROTON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aexaroton_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in AEXAROTON_CONSTS:
        return AEXAROTON_CONSTS[word]
    if word in AEXAROTON_FUNCS:
        return AEXAROTON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def AEXAROTON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _AEXAROTON_TOKEN.sub(_aexaroton_replace, text)
