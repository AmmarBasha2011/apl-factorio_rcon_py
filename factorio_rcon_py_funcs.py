"""مولّد تلقائياً — مكتبة factorio_rcon_py لـ APL.

مكتبة factorio_rcon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية factorio_rcon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FACTORIO_RCON_PY_FUNCS = {
    "فاكتوريو_ركون_RCON_أساس_خطأ": "factorio_rcon.RCONBaseError",
    "فاكتوريو_ركون_RCON_ريسيف_خطأ": "factorio_rcon.RCONReceiveError",
    "فاكتوريو_ركون_RCON_سيند_خطأ": "factorio_rcon.RCONSendError",
    "فاكتوريو_ركون_RCON_شاريد_أساس": "factorio_rcon.RCONSharedBase",
    "فاكتوريو_ركون_RCON_شاريد_أساس_بارس_ميساج": "factorio_rcon.RCONSharedBase.parse_message",
    "فاكتوريو_ركون_RCON_شاريد_أساس_بويلد_ميساج": "factorio_rcon.RCONSharedBase.build_message",
    "فاكتوريو_ركون_RCON_شاريد_أساس_جلب_يد": "factorio_rcon.RCONSharedBase.get_id",
    "فاكتوريو_ركون_RCON_كلوسيد": "factorio_rcon.RCONClosed",
    "فاكتوريو_ركون_RCON_كلينت": "factorio_rcon.RCONClient",
    "فاكتوريو_ركون_RCON_كلينت_أغلق": "factorio_rcon.RCONClient.close",
    "فاكتوريو_ركون_RCON_كلينت_ريسيف_باكيت": "factorio_rcon.RCONClient.receive_packet",
    "فاكتوريو_ركون_RCON_كلينت_ريسيف_بالضبط": "factorio_rcon.RCONClient.receive_exactly",
    "فاكتوريو_ركون_RCON_كلينت_سيند_باكيت": "factorio_rcon.RCONClient.send_packet",
    "فاكتوريو_ركون_RCON_كلينت_سيند_كوماند": "factorio_rcon.RCONClient.send_command",
    "فاكتوريو_ركون_RCON_كلينت_سيند_كوماندس": "factorio_rcon.RCONClient.send_commands",
    "فاكتوريو_ركون_RCON_كلينت_كونيكت": "factorio_rcon.RCONClient.connect",
    "فاكتوريو_ركون_RCON_كونيكت_خطأ": "factorio_rcon.RCONConnectError",
    "فاكتوريو_ركون_RCON_ميساج": "factorio_rcon.RCONMessage",
    "فاكتوريو_ركون_RCON_نوت_كونيكتيد": "factorio_rcon.RCONNotConnected",
    "فاكتوريو_ركون_RCON_نيتورك_خطأ": "factorio_rcon.RCONNetworkError",
    "فاكتوريو_ركون_اسينك_RCON_كلينت": "factorio_rcon.AsyncRCONClient",
    "فاكتوريو_ركون_اسينك_RCON_كلينت_أغلق": "factorio_rcon.AsyncRCONClient.close",
    "فاكتوريو_ركون_اسينك_RCON_كلينت_ريسيف_باكيت": "factorio_rcon.AsyncRCONClient.receive_packet",
    "فاكتوريو_ركون_اسينك_RCON_كلينت_ريسيف_بالضبط": "factorio_rcon.AsyncRCONClient.receive_exactly",
    "فاكتوريو_ركون_اسينك_RCON_كلينت_سيند_باكيت": "factorio_rcon.AsyncRCONClient.send_packet",
    "فاكتوريو_ركون_اسينك_RCON_كلينت_سيند_كوماند": "factorio_rcon.AsyncRCONClient.send_command",
    "فاكتوريو_ركون_اسينك_RCON_كلينت_سيند_كوماندس": "factorio_rcon.AsyncRCONClient.send_commands",
    "فاكتوريو_ركون_اسينك_RCON_كلينت_كونيكت": "factorio_rcon.AsyncRCONClient.connect",
    "فاكتوريو_ركون_باكيت_نوع": "factorio_rcon.PacketType",
    "فاكتوريو_ركون_ينفاليد_باسورد": "factorio_rcon.InvalidPassword",
    "فاكتوريو_ركون_ينفاليد_ريسبونس": "factorio_rcon.InvalidResponse",
}

FACTORIO_RCON_PY_CONSTS = {
    "فاكتوريو_ركون_باكيت_نوع_AUTH": "factorio_rcon.PacketType.AUTH",
    "فاكتوريو_ركون_باكيت_نوع_AUTH_ريسبونس": "factorio_rcon.PacketType.AUTH_RESPONSE",
    "فاكتوريو_ركون_باكيت_نوع_ريسبونس_VALUE": "factorio_rcon.PacketType.RESPONSE_VALUE",
    "فاكتوريو_ركون_باكيت_نوع_يكسيكوماند": "factorio_rcon.PacketType.EXECCOMMAND",
}

IMPORT_MODULES = ['factorio_rcon']
IMPORT_CHECK = r"(?<![\w.])(?:factorio_rcon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FACTORIO_RCON_PY_HELP = [
    "# factorio_rcon_py - مكتبة factorio_rcon للغة APL",
]

_FACTORIO_RCON_PY_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _factorio_rcon_py_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FACTORIO_RCON_PY_CONSTS:
        return FACTORIO_RCON_PY_CONSTS[word]
    if word in FACTORIO_RCON_PY_FUNCS:
        return FACTORIO_RCON_PY_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FACTORIO_RCON_PY_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FACTORIO_RCON_PY_TOKEN.sub(_factorio_rcon_py_replace, text)
