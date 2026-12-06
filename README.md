# مكتبة factorio_rcon_py للغة APL

مكتبة factorio_rcon للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `factorio_rcon`.

## التثبيت

```
عمار مكتبة تحميل factorio_rcon_py
```

أو من داخل مشروعك:

```apl
استورد factorio_rcon
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `factorio_rcon`، فلازم تكون متسطبة:

```
pip install factorio-rcon-py
```

## الكلمات اللي بتضيفها

**35 عنصراً عربياً** (الدوال: 31، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فاكتوريو_ركون_RCON_أساس_خطأ` | `factorio_rcon.RCONBaseError` | دالة |
| `فاكتوريو_ركون_RCON_ريسيف_خطأ` | `factorio_rcon.RCONReceiveError` | دالة |
| `فاكتوريو_ركون_RCON_سيند_خطأ` | `factorio_rcon.RCONSendError` | دالة |
| `فاكتوريو_ركون_RCON_شاريد_أساس` | `factorio_rcon.RCONSharedBase` | دالة |
| `فاكتوريو_ركون_RCON_شاريد_أساس_بارس_ميساج` | `factorio_rcon.RCONSharedBase.parse_message` | دالة |
| `فاكتوريو_ركون_RCON_شاريد_أساس_بويلد_ميساج` | `factorio_rcon.RCONSharedBase.build_message` | دالة |
| `فاكتوريو_ركون_RCON_شاريد_أساس_جلب_يد` | `factorio_rcon.RCONSharedBase.get_id` | دالة |
| `فاكتوريو_ركون_RCON_كلوسيد` | `factorio_rcon.RCONClosed` | دالة |
| `فاكتوريو_ركون_RCON_كلينت` | `factorio_rcon.RCONClient` | دالة |
| `فاكتوريو_ركون_RCON_كلينت_أغلق` | `factorio_rcon.RCONClient.close` | دالة |
| `فاكتوريو_ركون_RCON_كلينت_ريسيف_باكيت` | `factorio_rcon.RCONClient.receive_packet` | دالة |
| `فاكتوريو_ركون_RCON_كلينت_ريسيف_بالضبط` | `factorio_rcon.RCONClient.receive_exactly` | دالة |
| `فاكتوريو_ركون_RCON_كلينت_سيند_باكيت` | `factorio_rcon.RCONClient.send_packet` | دالة |
| `فاكتوريو_ركون_RCON_كلينت_سيند_كوماند` | `factorio_rcon.RCONClient.send_command` | دالة |
| `فاكتوريو_ركون_RCON_كلينت_سيند_كوماندس` | `factorio_rcon.RCONClient.send_commands` | دالة |
| `فاكتوريو_ركون_RCON_كلينت_كونيكت` | `factorio_rcon.RCONClient.connect` | دالة |
| `فاكتوريو_ركون_RCON_كونيكت_خطأ` | `factorio_rcon.RCONConnectError` | دالة |
| `فاكتوريو_ركون_RCON_ميساج` | `factorio_rcon.RCONMessage` | دالة |
| `فاكتوريو_ركون_RCON_نوت_كونيكتيد` | `factorio_rcon.RCONNotConnected` | دالة |
| `فاكتوريو_ركون_RCON_نيتورك_خطأ` | `factorio_rcon.RCONNetworkError` | دالة |
| `فاكتوريو_ركون_اسينك_RCON_كلينت` | `factorio_rcon.AsyncRCONClient` | دالة |
| `فاكتوريو_ركون_اسينك_RCON_كلينت_أغلق` | `factorio_rcon.AsyncRCONClient.close` | دالة |
| `فاكتوريو_ركون_اسينك_RCON_كلينت_ريسيف_باكيت` | `factorio_rcon.AsyncRCONClient.receive_packet` | دالة |
| `فاكتوريو_ركون_اسينك_RCON_كلينت_ريسيف_بالضبط` | `factorio_rcon.AsyncRCONClient.receive_exactly` | دالة |
| `فاكتوريو_ركون_اسينك_RCON_كلينت_سيند_باكيت` | `factorio_rcon.AsyncRCONClient.send_packet` | دالة |
| `فاكتوريو_ركون_اسينك_RCON_كلينت_سيند_كوماند` | `factorio_rcon.AsyncRCONClient.send_command` | دالة |
| `فاكتوريو_ركون_اسينك_RCON_كلينت_سيند_كوماندس` | `factorio_rcon.AsyncRCONClient.send_commands` | دالة |
| `فاكتوريو_ركون_اسينك_RCON_كلينت_كونيكت` | `factorio_rcon.AsyncRCONClient.connect` | دالة |
| `فاكتوريو_ركون_باكيت_نوع` | `factorio_rcon.PacketType` | دالة |
| `فاكتوريو_ركون_ينفاليد_باسورد` | `factorio_rcon.InvalidPassword` | دالة |
| `فاكتوريو_ركون_ينفاليد_ريسبونس` | `factorio_rcon.InvalidResponse` | دالة |
| `فاكتوريو_ركون_باكيت_نوع_AUTH` | `factorio_rcon.PacketType.AUTH` | ثابت |
| `فاكتوريو_ركون_باكيت_نوع_AUTH_ريسبونس` | `factorio_rcon.PacketType.AUTH_RESPONSE` | ثابت |
| `فاكتوريو_ركون_باكيت_نوع_ريسبونس_VALUE` | `factorio_rcon.PacketType.RESPONSE_VALUE` | ثابت |
| `فاكتوريو_ركون_باكيت_نوع_يكسيكوماند` | `factorio_rcon.PacketType.EXECCOMMAND` | ثابت |
