from helpers.identity import owner_text
import asyncio
from pyrogram import filters
from pyrogram.errors import FloodWait
from config import Config
from core.clients import bot
from database.المستخدمين import get_user_ids
from database.chats import get_chat_ids

@bot.on_message(filters.command(["broadcast", "bcast"], ["/", "!"]) & filters.user(Config.OWNER_ID) & filters.private)
async def _bcast_cmd(_c, _m):
    if len(_m.command) < 2:
        return await owner_reply(_m, "**⚠️ طريقة الاستخدام:** `/broadcast المستخدمين` OR `/broadcast المجموعات` (Reply to a message)")

    target = _m.command[1].lower()
    if target not in ["المستخدمين", "المجموعات"]:
        return await owner_reply(_m, "**⚠️ Target must be 'المستخدمين' or 'المجموعات'.**")

    msg_to_send = _m.reply_to_message

    # We use copy_message so it supports photos, videos, buttons, and formatting!
    if not msg_to_send:
        return await owner_reply(_m, "**⚠️ ردّ على رسالة (نص أو صورة أو فيديو) حتى أذيعها.**")

    _aux = await owner_reply(_m, f"**⏳ عم جيب {target} من قاعدة البيانات...**")

    # Fetch IDs from your database
    if target == "المستخدمين":
        chats = await get_user_ids()
    else:
        chats = await get_chat_ids()

    total_chats = len(chats)
    if total_chats == 0:
        return await owner_edit(_aux, f"**❌ ما في {target} موجودين بقاعدة البيانات.**")

    await owner_edit(_aux, f"**🔄 عم بلّش الإذاعة إلى {total_chats} {target}...**\n\n*(ممكن تاخد العملية وقت، ورح توصلك التحديثات هون.)*")

    successful = 0
    failed = 0

    # The broadcast loop
    for i, chat_id in enumerate(chats):
        try:
            # copy_message perfectly mirrors your replied message to the target
            await msg_to_send.copy(chat_id)
            successful += 1

            # 🌟 CRITICAL: 0.1s delay keeps you under Telegram's global broadcast limits
            await asyncio.sleep(0.1)

        except FloodWait as e:
            # 🌟 CRITICAL: If Telegram says "slow down", the bot pauses automatically, then continues!
            await asyncio.sleep(e.value + 1)
            try:
                await msg_to_send.copy(chat_id)
                successful += 1
            except:
                failed += 1
        except Exception:
            # User blocked the bot, group was deleted, etc.
            failed += 1

        # Update the owner every 500 messages so we don't spam edit requests
        if (i + 1) % 500 == 0:
            try:
                await owner_edit(_aux,
                    f"**📣 الإذاعة قيد التنفيذ...**\n\n"
                    f"**🎯 الهدف:** `{target.title()}`\n"
                    f"**📈 الإجمالي:** `{total_chats}`\n"
                    f"**✅ تم الإرسال:** `{successful}`\n"
                    f"**❌ فشل:** `{failed}`\n"
                    f"**⏳ المتبقي:** `{total_chats - (successful + failed)}`"
                )
            except:
                pass

    # Final Summary
    await owner_edit(_aux,
        f"**✅ اكتملت الإذاعة!**\n\n"
        f"**🎯 الهدف:** `{target.title()}`\n"
        f"**📈 الإجمالي الموجود:** `{total_chats}`\n"
        f"**✅ Successfully تم الإرسال:** `{successful}`\n"
        f"**❌ فشل (حظر البوت أو مغادرة المجموعة):** `{failed}`"
    )

async def owner_reply(message, text):
    return await message.reply_text(owner_text(text))

async def owner_edit(message, text):
    return await message.edit(owner_text(text))
