import random
from html import escape
from helpers.style import card
from helpers.identity import is_owner, owner_note
from pyrogram import filters
from pyrogram.enums import ParseMode
from core.clients import bot, voice
from helpers.queue import queues, stop_playback, chat_locks, repeat_modes
from helpers.player import advance, is_dj, queue_text, controls as player_controls

async def action(client, chat_id, user, command, args):
    if command in ('queue', 'now'):
        return queue_text(chat_id) if command == 'queue' else (f"تعمل الآن: {queues[chat_id][0]['title']}" if queues.get(chat_id) else 'ما في أغنية عم تشتغل حالياً.')
    if not await is_dj(client, chat_id, user):
        return 'بس مشرفو المجموعة فيهن يتحكّموا بالتشغيل أو يعدّلوا قائمة الانتظار.'
    async with chat_locks[chat_id]:
        if command in ('stop', 'end'):
            await stop_playback(chat_id)
            return '◇ انتهت الجلسة وتم إيقاف التشغيل ومسح الطلبات القادمة.'
        queue = queues.get(chat_id)
        if not queue:
            return 'ما في تشغيل حالياً. اكتب تشغيل أولاً.'
        if command == 'pause':
            await voice.pause_stream(chat_id)
            return 'تم إيقاف التشغيل مؤقتاً.'
        if command == 'resume':
            await voice.resume_stream(chat_id)
            return 'تم استئناف التشغيل.'
        if command in ('skip', 'next'):
            await advance(chat_id, manual=True)
            return 'تم تخطي الأغنية.'
        if command == 'shuffle':
            upcoming = queue[1:]
            random.shuffle(upcoming)
            queue[1:] = upcoming
            return 'تم خلط الأغاني القادمة.'
        if command == 'clearqueue':
            del queue[1:]
            return 'تم مسح الأغاني القادمة.'
        if command == 'repeat':
            if len(args) != 1 or args[0] not in ('off', 'one', 'all'):
                return 'استخدم تكرار إيقاف أو تكرار أغنية أو تكرار الكل.'
            repeat_modes[chat_id] = args[0]
            return f'التكرار: {dict(off="متوقف", one="أغنية واحدة", all="كل القائمة")[args[0]]}'
        try:
            positions = [int(a) for a in args]
            if len(positions) != (2 if command == 'move' else 1):
                raise ValueError
            if any(p < 1 or p >= len(queue) for p in positions):
                raise ValueError
        except ValueError:
            return 'أدخل أرقاماً صحيحة. مثال: حذف 2 أو نقل 3 1.'
        item = queue.pop(positions[0])
        if command == 'move':
            queue.insert(positions[1], item)
            return 'تم تغيير ترتيب قائمة الانتظار.'
        return f'تم حذف: {item["title"]}'

@bot.on_message(filters.command(['pause','resume','skip','next','stop','end','queue','now','shuffle','repeat','remove','move','clearqueue']) & filters.group)
async def player_command(client, message):
    try:
        text = await action(client, message.chat.id, message.from_user, message.command[0].lower(), message.command[1:])
    except Exception:
        text = 'ما قدرت أعدّل التشغيل. تأكد من المحادثة الصوتية وصلاحيات البوت.'
    await message.reply_text(card('أمرك، ريشاب' if is_owner(message.from_user) else 'غرفة الاستماع', '<blockquote>' + escape(text[:3200]) + '</blockquote>', owner_note(message.from_user)), parse_mode=ParseMode.HTML)

@bot.on_callback_query(filters.regex(r'^music_(pause|resume|skip|stop|queue)$'))
async def player_button(client, query):
    if not query.message:
        return await query.answer('هذا الزر غير متاح حالياً.', show_alert=True)
    await query.answer()
    try:
        text = await action(client, query.message.chat.id, query.from_user, query.data[6:], [])
    except Exception:
        text = 'ما قدرت أعدّل التشغيل. تأكد من المحادثة الصوتية وصلاحيات البوت.'
    panel = card('أمرك، ريشاب' if is_owner(query.from_user) else 'غرفة الاستماع', '<blockquote>' + escape(text[:3200]) + '</blockquote>', owner_note(query.from_user))
    try:
        if query.message.photo:
            await query.message.edit_caption(caption=panel, parse_mode=ParseMode.HTML, reply_markup=player_controls())
        else:
            await query.message.edit_text(panel, parse_mode=ParseMode.HTML, reply_markup=player_controls())
    except Exception:
        await query.message.reply_text(panel, parse_mode=ParseMode.HTML, reply_markup=player_controls())
