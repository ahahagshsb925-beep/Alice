from time import perf_counter

from pyrogram import filters
from pyrogram.enums import ParseMode

from core.clients import bot
from helpers.notifications import bounded
from helpers.style import card, edit_panel
from helpers.utils import uptime
from helpers.version import VERSION


@bot.on_message(filters.command('ping'))
async def ping_command(client, message):
    started = perf_counter()
    reply = await bounded(client.send_message(
        message.chat.id, card('فحص الاتصال؟', 'عم افحص الاتصال…'),
        parse_mode=ParseMode.HTML,
    ))
    elapsed_ms = (perf_counter() - started) * 1000
    text = card('الاتصال شغّال!',
                '<blockquote>الصوت واضح، أنا جاهز.</blockquote>\n'
                f'<b>الإصدار</b> · {VERSION}\n'
                f'<b>استجابة تيليغرام</b> · {elapsed_ms:.0f} مللي ثانية\n'
                f'<b>مدة التشغيل</b> · {uptime()}')
    await edit_panel(reply, text, None, image='assets/alice-ping-v2.png')
