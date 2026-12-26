"""Arabic, no-prefix command aliases for Alice.

English slash commands remain available internally for compatibility, while the
public Arabic interface accepts plain text such as: تشغيل اسم الأغنية.
"""
from pyrogram import filters
from pyrogram.enums import ChatType

from config import Config
from core.clients import bot

from plugins.start import welcome
from plugins.callbacks import help_command
from plugins.ping import ping_command
from plugins.play import play_command
from plugins.search import search
from plugins.controls import player_command
from plugins.admin_db import (
    _db_stats_cmd, _clean_groups_cmd, _clean_users_cmd, _top_players,
)
from plugins.broadcast import _bcast_cmd
from plugins.logs import logs_command
from plugins.stats import stats_command
from plugins.update import update_command


class ArabicMessage:
    """Expose the normal Pyrogram message plus a parsed legacy command."""
    def __init__(self, message, command, args):
        self._message = message
        self.command = [command, *args]

    def __getattr__(self, name):
        return getattr(self._message, name)


ROUTES = {
    "ابدأ": (welcome, "start", False),
    "مساعدة": (help_command, "help", False),
    "فحص": (ping_command, "ping", False),
    "تشغيل": (play_command, "play", False),
    "بحث": (search, "search", False),
    "إيقاف": (player_command, "pause", False),
    "استئناف": (player_command, "resume", False),
    "تخطي": (player_command, "skip", False),
    "التالي": (player_command, "next", False),
    "إنهاء": (player_command, "stop", False),
    "وقف": (player_command, "stop", False),
    "انتظار": (player_command, "queue", False),
    "الآن": (player_command, "now", False),
    "خلط": (player_command, "shuffle", False),
    "تكرار": (player_command, "repeat", False),
    "حذف": (player_command, "remove", False),
    "نقل": (player_command, "move", False),
    "مسح_الانتظار": (player_command, "clearqueue", False),
    "إحصائيات": (stats_command, "stats", True),
    "إحصائيات_القاعدة": (_db_stats_cmd, "dbstats", True),
    "تنظيف_المجموعات": (_clean_groups_cmd, "cleanchats", True),
    "تنظيف_المستخدمين": (_clean_users_cmd, "cleanusers", True),
    "الأكثر_استماعاً": (_top_players, "top", True),
    "سجل": (logs_command, "logs", True),
    "تحديث": (update_command, "update", True),
    "إذاعة": (_bcast_cmd, "broadcast", True),
}


@bot.on_message(filters.text & (filters.private | filters.group), group=-1)
async def arabic_command_router(client, message):
    if not message.from_user or not message.text:
        return
    parts = message.text.strip().split()
    if not parts:
        return
    command_key = parts[0]
    consumed = 1
    if len(parts) > 1:
        phrase = " ".join(parts[:2])
        aliases = {
            "مسح الانتظار": "مسح_الانتظار",
            "إحصائيات القاعدة": "إحصائيات_القاعدة",
            "تنظيف المجموعات": "تنظيف_المجموعات",
            "تنظيف المستخدمين": "تنظيف_المستخدمين",
            "الأكثر استماعاً": "الأكثر_استماعاً",
        }
        if phrase in aliases:
            command_key = aliases[phrase]
            consumed = 2
    route = ROUTES.get(command_key)
    if not route:
        return
    handler, legacy_name, owner_only = route
    if owner_only and (message.from_user.id != Config.OWNER_ID or message.chat.type != ChatType.PRIVATE):
        return await message.reply_text("هالأمر مخصص للمطوّر.")
    if legacy_name in ("play", "search") and message.chat.type not in (ChatType.GROUP, ChatType.SUPERGROUP):
        return await message.reply_text("استخدم هالأمر داخل المجموعة.")
    args = parts[consumed:]
    if legacy_name == "broadcast" and args:
        args[0] = {"مستخدمين": "المستخدمين", "مجموعات": "المجموعات", "المستخدمين": "المستخدمين", "المجموعات": "المجموعات"}.get(args[0], args[0])
    if legacy_name == "repeat" and args:
        args[0] = {"إيقاف": "off", "أغنية": "one", "الكل": "all"}.get(args[0], args[0])
    proxy = ArabicMessage(message, legacy_name, args)
    await handler(client, proxy)
