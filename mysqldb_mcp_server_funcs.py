"""مولّد تلقائياً — مكتبة mysqldb_mcp_server لـ APL.

مكتبة mysqldb_mcp_server للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mysqldb_mcp_server، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MYSQLDB_MCP_SERVER_FUNCS = {
    "ميسقلدب_مكب_سيرفير_إعداد_إعداد": "mysqldb_mcp_server.config.Config",
    "ميسقلدب_مكب_سيرفير_إعداد_إعداد_خطأ": "mysqldb_mcp_server.config.ConfigError",
    "ميسقلدب_مكب_سيرفير_إعداد_إعداد_فروم_ينف": "mysqldb_mcp_server.config.Config.from_env",
    "ميسقلدب_مكب_سيرفير_بريفيليجيس_اسم_بريفيليجيس": "mysqldb_mcp_server.privileges.name_privileges",
    "ميسقلدب_مكب_سيرفير_بريفيليجيس_اكاونت_خطأ": "mysqldb_mcp_server.privileges.AccountError",
    "ميسقلدب_مكب_سيرفير_بريفيليجيس_اكتب_بريفيليجيس": "mysqldb_mcp_server.privileges.write_privileges",
    "ميسقلدب_مكب_سيرفير_بريفيليجيس_تشيك_اقرأ_فقط_اكاونت": "mysqldb_mcp_server.privileges.check_read_only_account",
    "ميسقلدب_مكب_سيرفير_بريفيليجيس_يكسترا_بريفيليجيس": "mysqldb_mcp_server.privileges.extra_privileges",
    "ميسقلدب_مكب_سيرفير_داتاباس_تيميد_اوت": "mysqldb_mcp_server.database.TimedOut",
    "ميسقلدب_مكب_سيرفير_داتاباس_تيميد_اوت_ميساج": "mysqldb_mcp_server.database.TimedOut.message",
    "ميسقلدب_مكب_سيرفير_داتاباس_داتاباس": "mysqldb_mcp_server.database.Database",
    "ميسقلدب_مكب_سيرفير_داتاباس_داتاباس_شوت_دون": "mysqldb_mcp_server.database.Database.shut_down",
    "ميسقلدب_مكب_سيرفير_داتاباس_داتاباس_كويري": "mysqldb_mcp_server.database.Database.query",
    "ميسقلدب_مكب_سيرفير_داتاباس_داتاباس_يكسيكوت": "mysqldb_mcp_server.database.Database.execute",
    "ميسقلدب_مكب_سيرفير_ريسولتس_اقرأ_روس": "mysqldb_mcp_server.results.read_rows",
    "ميسقلدب_مكب_سيرفير_ريسولتس_درين": "mysqldb_mcp_server.results.drain",
    "ميسقلدب_مكب_سيرفير_ريسولتس_كولومن": "mysqldb_mcp_server.results.Column",
    "ميسقلدب_مكب_سيرفير_ريسولتس_كويري_نتيجة": "mysqldb_mcp_server.results.QueryResult",
    "ميسقلدب_مكب_سيرفير_ريسولتس_يكسيكوت_نتيجة": "mysqldb_mcp_server.results.ExecuteResult",
    "ميسقلدب_مكب_سيرفير_ستاتيمينتس_أول_كيورد": "mysqldb_mcp_server.statements.first_keyword",
    "ميسقلدب_مكب_سيرفير_ستاتيمينتس_اقرأ_فقط_فيولاتيون": "mysqldb_mcp_server.statements.read_only_violation",
    "ميسقلدب_مكب_سيرفير_سيرفير_بويلد_سيرفير": "mysqldb_mcp_server.server.build_server",
    "ميسقلدب_مكب_سيرفير_سيرفير_كويري_ديسكريبتيون": "mysqldb_mcp_server.server.query_description",
    "ميسقلدب_مكب_سيرفير_سيرفير_مين": "mysqldb_mcp_server.server.main",
    "ميسقلدب_مكب_سيرفير_سيرفير_يكسيكوت_ديسكريبتيون": "mysqldb_mcp_server.server.execute_description",
    "ميسقلدب_مكب_سيرفير_سيسيون_اباندونيد_خطأ": "mysqldb_mcp_server.session.AbandonedError",
    "ميسقلدب_مكب_سيرفير_سيسيون_سيسيون": "mysqldb_mcp_server.session.Session",
    "ميسقلدب_مكب_سيرفير_سيسيون_سيسيون_إيقاف": "mysqldb_mcp_server.session.Session.stop",
    "ميسقلدب_مكب_سيرفير_سيسيون_سيسيون_اباندون": "mysqldb_mcp_server.session.Session.abandon",
    "ميسقلدب_مكب_سيرفير_سيسيون_سيسيون_شغّل": "mysqldb_mcp_server.session.Session.run",
    "ميسقلدب_مكب_سيرفير_قيم_إلى_جسون": "mysqldb_mcp_server.values.to_json",
    "ميسقلدب_مكب_سيرفير_قيم_جسون_حجم": "mysqldb_mcp_server.values.json_size",
    "ميسقلدب_مكب_سيرفير_قيم_نوع_اسم": "mysqldb_mcp_server.values.type_name",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_أول_سطر": "mysqldb_mcp_server.connection.first_line",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_اقرأ_حد_خطأ": "mysqldb_mcp_server.connection.ReadLimitError",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_ديسكريب": "mysqldb_mcp_server.connection.describe",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكت": "mysqldb_mcp_server.connection.connect",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكت_جات": "mysqldb_mcp_server.connection.ConnectGate",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكت_جات_محاولة": "mysqldb_mcp_server.connection.ConnectGate.attempt",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكت_ريفوسيد_خطأ": "mysqldb_mcp_server.connection.ConnectRefusedError",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون": "mysqldb_mcp_server.connection.Connection",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون_أغلق": "mysqldb_mcp_server.connection.Connection.close",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون_ابورت": "mysqldb_mcp_server.connection.Connection.abort",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون_تجاهل": "mysqldb_mcp_server.connection.Connection.discard",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون_روس": "mysqldb_mcp_server.connection.Connection.rows",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون_يدينتيتي": "mysqldb_mcp_server.connection.Connection.identity",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كيل": "mysqldb_mcp_server.connection.kill",
}

MYSQLDB_MCP_SERVER_CONSTS = {
    "ميسقلدب_مكب_سيرفير_داتاباس_MAX_SQL_طول": "mysqldb_mcp_server.database.MAX_SQL_LENGTH",
    "ميسقلدب_مكب_سيرفير_داتاباس_STOP_ثوانٍ": "mysqldb_mcp_server.database.STOP_SECONDS",
    "ميسقلدب_مكب_سيرفير_داتاباس_شوتدون_ثوانٍ": "mysqldb_mcp_server.database.SHUTDOWN_SECONDS",
    "ميسقلدب_مكب_سيرفير_داتاباس_كونكورينت_CALLS": "mysqldb_mcp_server.database.CONCURRENT_CALLS",
    "ميسقلدب_مكب_سيرفير_ريسولتس_MAX_نتيجة_BYTES": "mysqldb_mcp_server.results.MAX_RESULT_BYTES",
    "ميسقلدب_مكب_سيرفير_ريسولتس_MAX_وارنينجس": "mysqldb_mcp_server.results.MAX_WARNINGS",
    "ميسقلدب_مكب_سيرفير_ريسولتس_ROWS_READ_LIMIT": "mysqldb_mcp_server.results.ROWS_READ_LIMIT",
    "ميسقلدب_مكب_سيرفير_ريسولتس_ميتاداتا_READ_LIMIT": "mysqldb_mcp_server.results.METADATA_READ_LIMIT",
    "ميسقلدب_مكب_سيرفير_ريسولتس_يكسيكوت_ROW_LIMIT": "mysqldb_mcp_server.results.EXECUTE_ROW_LIMIT",
    "ميسقلدب_مكب_سيرفير_ستاتيمينتس_FILE_اوتبوت": "mysqldb_mcp_server.statements.FILE_OUTPUT",
    "ميسقلدب_مكب_سيرفير_ستاتيمينتس_NOT_A_READ": "mysqldb_mcp_server.statements.NOT_A_READ",
    "ميسقلدب_مكب_سيرفير_ستاتيمينتس_WRITE": "mysqldb_mcp_server.statements.WRITE",
    "ميسقلدب_مكب_سيرفير_ستاتيمينتس_يكسيكوتابل_كومينت": "mysqldb_mcp_server.statements.EXECUTABLE_COMMENT",
    "ميسقلدب_مكب_سيرفير_سيرفير_MAX_نتيجة_BYTES": "mysqldb_mcp_server.server.MAX_RESULT_BYTES",
    "ميسقلدب_مكب_سيرفير_سيرفير_ينستروكتيونس": "mysqldb_mcp_server.server.INSTRUCTIONS",
    "ميسقلدب_مكب_سيرفير_سيسيون_KILL_ثوانٍ": "mysqldb_mcp_server.session.KILL_SECONDS",
    "ميسقلدب_مكب_سيرفير_سيسيون_STOP_GRACE": "mysqldb_mcp_server.session.STOP_GRACE",
    "ميسقلدب_مكب_سيرفير_سيسيون_STOP_ثوانٍ": "mysqldb_mcp_server.session.STOP_SECONDS",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_KILL_ثوانٍ": "mysqldb_mcp_server.connection.KILL_SECONDS",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_KILL_مهلة": "mysqldb_mcp_server.connection.KILL_TIMEOUT",
    "ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكت_كولدون": "mysqldb_mcp_server.connection.CONNECT_COOLDOWN",
}

IMPORT_MODULES = ['mysqldb_mcp_server', 'mysqldb_mcp_server.config', 'mysqldb_mcp_server.connection', 'mysqldb_mcp_server.database', 'mysqldb_mcp_server.privileges', 'mysqldb_mcp_server.results', 'mysqldb_mcp_server.server', 'mysqldb_mcp_server.session', 'mysqldb_mcp_server.statements', 'mysqldb_mcp_server.values']
IMPORT_CHECK = r"(?<![\w.])(?:mysqldb_mcp_server)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MYSQLDB_MCP_SERVER_HELP = [
    "# mysqldb_mcp_server - مكتبة mysqldb_mcp_server للغة APL",
]

_MYSQLDB_MCP_SERVER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mysqldb_mcp_server_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MYSQLDB_MCP_SERVER_CONSTS:
        return MYSQLDB_MCP_SERVER_CONSTS[word]
    if word in MYSQLDB_MCP_SERVER_FUNCS:
        return MYSQLDB_MCP_SERVER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MYSQLDB_MCP_SERVER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MYSQLDB_MCP_SERVER_TOKEN.sub(_mysqldb_mcp_server_replace, text)
