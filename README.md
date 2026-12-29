Last updated: 2026-12-08

# مكتبة mysqldb_mcp_server للغة APL

مكتبة mysqldb_mcp_server للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mysqldb_mcp_server`.

## التثبيت

```
عمار مكتبة تحميل mysqldb_mcp_server
```

أو من داخل مشروعك:

```apl
استورد mysqldb_mcp_server
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mysqldb_mcp_server`، فلازم تكون متسطبة:

```
pip install mysqldb-mcp-server
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 47، الثوابت: 21).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `ميسقلدب_مكب_سيرفير_إعداد_إعداد` | `mysqldb_mcp_server.config.Config` | دالة |
| `ميسقلدب_مكب_سيرفير_إعداد_إعداد_خطأ` | `mysqldb_mcp_server.config.ConfigError` | دالة |
| `ميسقلدب_مكب_سيرفير_إعداد_إعداد_فروم_ينف` | `mysqldb_mcp_server.config.Config.from_env` | دالة |
| `ميسقلدب_مكب_سيرفير_بريفيليجيس_اسم_بريفيليجيس` | `mysqldb_mcp_server.privileges.name_privileges` | دالة |
| `ميسقلدب_مكب_سيرفير_بريفيليجيس_اكاونت_خطأ` | `mysqldb_mcp_server.privileges.AccountError` | دالة |
| `ميسقلدب_مكب_سيرفير_بريفيليجيس_اكتب_بريفيليجيس` | `mysqldb_mcp_server.privileges.write_privileges` | دالة |
| `ميسقلدب_مكب_سيرفير_بريفيليجيس_تشيك_اقرأ_فقط_اكاونت` | `mysqldb_mcp_server.privileges.check_read_only_account` | دالة |
| `ميسقلدب_مكب_سيرفير_بريفيليجيس_يكسترا_بريفيليجيس` | `mysqldb_mcp_server.privileges.extra_privileges` | دالة |
| `ميسقلدب_مكب_سيرفير_داتاباس_تيميد_اوت` | `mysqldb_mcp_server.database.TimedOut` | دالة |
| `ميسقلدب_مكب_سيرفير_داتاباس_تيميد_اوت_ميساج` | `mysqldb_mcp_server.database.TimedOut.message` | دالة |
| `ميسقلدب_مكب_سيرفير_داتاباس_داتاباس` | `mysqldb_mcp_server.database.Database` | دالة |
| `ميسقلدب_مكب_سيرفير_داتاباس_داتاباس_شوت_دون` | `mysqldb_mcp_server.database.Database.shut_down` | دالة |
| `ميسقلدب_مكب_سيرفير_داتاباس_داتاباس_كويري` | `mysqldb_mcp_server.database.Database.query` | دالة |
| `ميسقلدب_مكب_سيرفير_داتاباس_داتاباس_يكسيكوت` | `mysqldb_mcp_server.database.Database.execute` | دالة |
| `ميسقلدب_مكب_سيرفير_ريسولتس_اقرأ_روس` | `mysqldb_mcp_server.results.read_rows` | دالة |
| `ميسقلدب_مكب_سيرفير_ريسولتس_درين` | `mysqldb_mcp_server.results.drain` | دالة |
| `ميسقلدب_مكب_سيرفير_ريسولتس_كولومن` | `mysqldb_mcp_server.results.Column` | دالة |
| `ميسقلدب_مكب_سيرفير_ريسولتس_كويري_نتيجة` | `mysqldb_mcp_server.results.QueryResult` | دالة |
| `ميسقلدب_مكب_سيرفير_ريسولتس_يكسيكوت_نتيجة` | `mysqldb_mcp_server.results.ExecuteResult` | دالة |
| `ميسقلدب_مكب_سيرفير_ستاتيمينتس_أول_كيورد` | `mysqldb_mcp_server.statements.first_keyword` | دالة |
| `ميسقلدب_مكب_سيرفير_ستاتيمينتس_اقرأ_فقط_فيولاتيون` | `mysqldb_mcp_server.statements.read_only_violation` | دالة |
| `ميسقلدب_مكب_سيرفير_سيرفير_بويلد_سيرفير` | `mysqldb_mcp_server.server.build_server` | دالة |
| `ميسقلدب_مكب_سيرفير_سيرفير_كويري_ديسكريبتيون` | `mysqldb_mcp_server.server.query_description` | دالة |
| `ميسقلدب_مكب_سيرفير_سيرفير_مين` | `mysqldb_mcp_server.server.main` | دالة |
| `ميسقلدب_مكب_سيرفير_سيرفير_يكسيكوت_ديسكريبتيون` | `mysqldb_mcp_server.server.execute_description` | دالة |
| `ميسقلدب_مكب_سيرفير_سيسيون_اباندونيد_خطأ` | `mysqldb_mcp_server.session.AbandonedError` | دالة |
| `ميسقلدب_مكب_سيرفير_سيسيون_سيسيون` | `mysqldb_mcp_server.session.Session` | دالة |
| `ميسقلدب_مكب_سيرفير_سيسيون_سيسيون_إيقاف` | `mysqldb_mcp_server.session.Session.stop` | دالة |
| `ميسقلدب_مكب_سيرفير_سيسيون_سيسيون_اباندون` | `mysqldb_mcp_server.session.Session.abandon` | دالة |
| `ميسقلدب_مكب_سيرفير_سيسيون_سيسيون_شغّل` | `mysqldb_mcp_server.session.Session.run` | دالة |
| `ميسقلدب_مكب_سيرفير_قيم_إلى_جسون` | `mysqldb_mcp_server.values.to_json` | دالة |
| `ميسقلدب_مكب_سيرفير_قيم_جسون_حجم` | `mysqldb_mcp_server.values.json_size` | دالة |
| `ميسقلدب_مكب_سيرفير_قيم_نوع_اسم` | `mysqldb_mcp_server.values.type_name` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_أول_سطر` | `mysqldb_mcp_server.connection.first_line` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_اقرأ_حد_خطأ` | `mysqldb_mcp_server.connection.ReadLimitError` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_ديسكريب` | `mysqldb_mcp_server.connection.describe` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكت` | `mysqldb_mcp_server.connection.connect` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكت_جات` | `mysqldb_mcp_server.connection.ConnectGate` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكت_جات_محاولة` | `mysqldb_mcp_server.connection.ConnectGate.attempt` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكت_ريفوسيد_خطأ` | `mysqldb_mcp_server.connection.ConnectRefusedError` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون` | `mysqldb_mcp_server.connection.Connection` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون_أغلق` | `mysqldb_mcp_server.connection.Connection.close` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون_ابورت` | `mysqldb_mcp_server.connection.Connection.abort` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون_تجاهل` | `mysqldb_mcp_server.connection.Connection.discard` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون_روس` | `mysqldb_mcp_server.connection.Connection.rows` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكتيون_يدينتيتي` | `mysqldb_mcp_server.connection.Connection.identity` | دالة |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كيل` | `mysqldb_mcp_server.connection.kill` | دالة |
| `ميسقلدب_مكب_سيرفير_داتاباس_MAX_SQL_طول` | `mysqldb_mcp_server.database.MAX_SQL_LENGTH` | ثابت |
| `ميسقلدب_مكب_سيرفير_داتاباس_STOP_ثوانٍ` | `mysqldb_mcp_server.database.STOP_SECONDS` | ثابت |
| `ميسقلدب_مكب_سيرفير_داتاباس_شوتدون_ثوانٍ` | `mysqldb_mcp_server.database.SHUTDOWN_SECONDS` | ثابت |
| `ميسقلدب_مكب_سيرفير_داتاباس_كونكورينت_CALLS` | `mysqldb_mcp_server.database.CONCURRENT_CALLS` | ثابت |
| `ميسقلدب_مكب_سيرفير_ريسولتس_MAX_نتيجة_BYTES` | `mysqldb_mcp_server.results.MAX_RESULT_BYTES` | ثابت |
| `ميسقلدب_مكب_سيرفير_ريسولتس_MAX_وارنينجس` | `mysqldb_mcp_server.results.MAX_WARNINGS` | ثابت |
| `ميسقلدب_مكب_سيرفير_ريسولتس_ROWS_READ_LIMIT` | `mysqldb_mcp_server.results.ROWS_READ_LIMIT` | ثابت |
| `ميسقلدب_مكب_سيرفير_ريسولتس_ميتاداتا_READ_LIMIT` | `mysqldb_mcp_server.results.METADATA_READ_LIMIT` | ثابت |
| `ميسقلدب_مكب_سيرفير_ريسولتس_يكسيكوت_ROW_LIMIT` | `mysqldb_mcp_server.results.EXECUTE_ROW_LIMIT` | ثابت |
| `ميسقلدب_مكب_سيرفير_ستاتيمينتس_FILE_اوتبوت` | `mysqldb_mcp_server.statements.FILE_OUTPUT` | ثابت |
| `ميسقلدب_مكب_سيرفير_ستاتيمينتس_NOT_A_READ` | `mysqldb_mcp_server.statements.NOT_A_READ` | ثابت |
| `ميسقلدب_مكب_سيرفير_ستاتيمينتس_WRITE` | `mysqldb_mcp_server.statements.WRITE` | ثابت |
| `ميسقلدب_مكب_سيرفير_ستاتيمينتس_يكسيكوتابل_كومينت` | `mysqldb_mcp_server.statements.EXECUTABLE_COMMENT` | ثابت |
| `ميسقلدب_مكب_سيرفير_سيرفير_MAX_نتيجة_BYTES` | `mysqldb_mcp_server.server.MAX_RESULT_BYTES` | ثابت |
| `ميسقلدب_مكب_سيرفير_سيرفير_ينستروكتيونس` | `mysqldb_mcp_server.server.INSTRUCTIONS` | ثابت |
| `ميسقلدب_مكب_سيرفير_سيسيون_KILL_ثوانٍ` | `mysqldb_mcp_server.session.KILL_SECONDS` | ثابت |
| `ميسقلدب_مكب_سيرفير_سيسيون_STOP_GRACE` | `mysqldb_mcp_server.session.STOP_GRACE` | ثابت |
| `ميسقلدب_مكب_سيرفير_سيسيون_STOP_ثوانٍ` | `mysqldb_mcp_server.session.STOP_SECONDS` | ثابت |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_KILL_ثوانٍ` | `mysqldb_mcp_server.connection.KILL_SECONDS` | ثابت |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_KILL_مهلة` | `mysqldb_mcp_server.connection.KILL_TIMEOUT` | ثابت |
| `ميسقلدب_مكب_سيرفير_كونيكتيون_كونيكت_كولدون` | `mysqldb_mcp_server.connection.CONNECT_COOLDOWN` | ثابت |
