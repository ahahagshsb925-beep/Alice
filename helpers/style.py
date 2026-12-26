"""Shared Telegram presentation; all variable text is escaped at the boundary."""
from html import escape
from helpers.version import VERSION
from pyrogram.enums import ParseMode
from pyrogram.types import InlineKeyboardButton as Button, InlineKeyboardMarkup as Keyboard
from pyrogram.errors import MessageNotModified

FOOTER = '<i>A L I C E  ·  غرفة الاستماع</i>'


def card(title, body, note=''):
    return f'<b>◇ {escape(title)}</b>\n\n{body}\n\n' + (f'{note}\n\n' if note else '') + FOOTER


def home(name, owner=False):
    if owner:
        return card('أهلاً بعودتك، Rishabh',
                    '<blockquote>♛ مطوّر Alice\nغرفتك، وبصمتك الموسيقية.</blockquote>\n\n'
                    'غرفة الاستماع جاهزة. اختر أغنيتك أو افتح لوحة المطوّر الخاصة.',
                    f'<b>الإصدار</b> · {VERSION}\n<b>اختيارك القادم</b> · <code>تشغيل اسم الأغنية</code>')
    return card(name, '<blockquote>أصحابك، موسيقاك، ولحظتك.</blockquote>\n\n'
                'غرفة استماع خاصة بمجموعتك على تيليغرام.\n'
                'ابحث عن أغنية، رتّب قائمة التشغيل، واستمتع.',
                f'<b>الإصدار</b> · {VERSION}\n<b>ابدأ بكتابة</b> <code>تشغيل اسم الأغنية</code>')


def home_buttons(username, support, owner=False):
    return Keyboard([
        [Button('＋ أضفني إلى مجموعتك', url=f'https://t.me/{username}?startgroup=true')],
        [Button('♛ لوحة المطوّر' if owner else '◇ دليل الاستخدام', callback_data='alice_help')],
        [Button('الدعم', url=support), Button('الخصوصية', callback_data='alice_privacy')],
    ])


PAGES = {
    'listen': ('01 · البحث والاستماع', '<blockquote>تشغيل اسم الأغنية\nبحث اسم الأغنية أو الفنان</blockquote>\n'
               'شغّل أغنية مباشرة أو اختر من خمس نتائج بحث. ويمكنك الرد على ملف صوتي بكلمة تشغيل.\n\n'
               '<blockquote expandable><b>أول جلسة إلك</b>\n'
               '1. أضف البوت إلى مجموعتك.\n2. امنحه صلاحيات إدارة المحادثة الصوتية ودعوة الحساب المساعد.\n'
               '3. افتح محادثة صوتية واكتب تشغيل.\n4. انضم للمحادثة الصوتية لتسمع الموسيقى.</blockquote>'),
    'controls': ('02 · المشغّل', '<blockquote>إيقاف · استئناف\nتخطي · إنهاء</blockquote>\n'
                 'مشرفو المجموعة يتحكّمون بالتشغيل، ويمكن للجميع طلب الموسيقى وعرض قائمة الانتظار.\n\n'
                 '<b>الآن</b> — الأغنية الحالية\n<b>انتظار</b> — الأغاني القادمة\n'
                 '<b>التالي</b> — انتقل للأغنية التالية\n<b>إنهاء</b> — أنهِ الجلسة وأوقف التشغيل'),
    'queue': ('03 · ترتيب قائمة الانتظار', '<blockquote>خلط\nتكرار إيقاف | أغنية | الكل</blockquote>\n'
              '<b>حذف 2</b> — احذف الأغنية الثانية من القائمة\n<b>نقل 3 1</b> — قدّم الأغنية الثالثة لأول القائمة\n'
              '<b>مسح_الانتظار</b> — أبقِ الأغنية الحالية فقط\n\n'
              '<blockquote expandable>تعديل القائمة متاح لمشرفي المجموعة. يبدأ الترقيم من الأغنية التالية. '
              'تكرار أغنية يعيد الحالية، وتكرار الكل يعيد القائمة كاملة. التخطي ينتقل للأغنية التالية.</blockquote>'),
    'care': ('04 · جلسة أفضل', '<blockquote>افتح محادثة صوتية، واسمح للحساب المساعد بالانضمام، ثم شغّل الموسيقى.</blockquote>\n'
             'إذا توقف الصوت، افحص اتصال الخادم واتصال تيليغرام. '
             'تأكد أن الحساب المساعد مسموح له بالتحدث.\n\n'
             '<blockquote expandable>يتم تجهيز الصوت قبل التشغيل، لذلك لا تحتاج خدمة الموسيقى أن تبقى متصلة طوال الأغنية. '
             'لازم يضل الخادم شغّال ومتصل. إذا ما قدر يجهّز أغنية، جرّب نتيجة تانية أو أرسل ملفاً صوتياً.</blockquote>'),
}


OWNER_PAGES = {
    'owner_stats': ('05 · الإحصائيات', '<blockquote>إحصائيات · إحصائيات_القاعدة · الأكثر_استماعاً</blockquote>\n'
                    '<b>إحصائيات</b> — مدة التشغيل والمستمعون والمجموعات والبث المباشر، مع زر تحديث.\n'
                    '<b>إحصائيات_القاعدة</b> — عدد المستخدمين والمجموعات ومرات التشغيل المحفوظة.\n'
                    '<b>الأكثر_استماعاً</b> — أكثر عشرة مستمعين تشغيلاً.\n\n'
                    '<b>سجل</b> — آخر سجلات التشخيص في الخاص؛ اكتب سجل 200 لعرض المزيد.\n'
                    '<b>تحديث</b> — تحقق من وجود إصدار جديد، وأكّد قبل التثبيت.\n'
                    '<i>متاحة للمطوّر في المحادثة الخاصة فقط.</i>'),
    'owner_broadcast': ('06 · الإذاعة', '<blockquote>إذاعة مستخدمين\nإذاعة مجموعات</blockquote>\n'
                        'ردّ على الرسالة التي تريد نسخها، ثم اختر الجمهور.\n\n'
                        'اكتب إذاعة مستخدمين أو إذاعة مجموعات، ثم ردّ على الرسالة المراد إرسالها.\n\n'
                        '<blockquote expandable>هذا الأمر يرسل نسخة فعلية من الرسالة إلى كل المستلمين المسجلين ضمن الفئة المختارة. '
                        'راجع الرسالة والجمهور قبل تنفيذ الأمر.</blockquote>'),
    'owner_database': ('07 · إدارة قاعدة البيانات', '<blockquote>تنظيف_المستخدمين\nتنظيف_المجموعات</blockquote>\n'
                       '<b>تنظيف_المستخدمين</b> — حذف حسابات المستخدمين المحذوفة المؤكدة.\n'
                       '<b>تنظيف_المجموعات</b> — حذف المجموعات التي تأكد أن البوت لم يعد فيها أو لم يعد مشرفاً.\n\n'
                       '<blockquote expandable>هذه الأوامر تعدّل السجلات المحفوظة. مشاكل الاتصال المؤقتة '
                       'لا تؤدي لحذف السجلات. التنظيف متاح للمطوّر في الخاص فقط.</blockquote>'),
}


def help_screen(page=None, owner=False):
    pages = {**PAGES, **(OWNER_PAGES if owner else {})}
    if page in pages:
        title, body = pages[page]
        return card(title, body), Keyboard([[Button('‹ الدليل', callback_data='alice_help'), Button('⌂ الرئيسية', callback_data='alice_home')]])
    rows = [
        [Button('01 · البحث', callback_data='guide_listen'), Button('02 · التشغيل', callback_data='guide_controls')],
        [Button('03 · الانتظار', callback_data='guide_queue'), Button('04 · الإعدادات', callback_data='guide_care')],
    ]
    if owner:
        rows += [[Button('05 · الإحصائيات', callback_data='guide_owner_stats')],
                 [Button('06 · الإذاعة', callback_data='guide_owner_broadcast'), Button('07 · إدارة قاعدة البيانات', callback_data='guide_owner_database')]]
    rows += [[Button('⌂ الرئيسية', callback_data='alice_home')]]
    return card('دليل المطوّر الخاص' if owner else 'دليل الاستماع', '<blockquote>كل الأوامر بمكانها.</blockquote>\n'
                '<b>للمستمعين</b> · اكتشاف الموسيقى ومعرفة الأغاني القادمة.\n'
                '<b>لمشرفي المجموعة</b> · التحكّم بالتشغيل وترتيب قائمة الانتظار.\n\n'
                '<code>ابدأ</code> لفتح الصفحة الرئيسية، و<code>مساعدة</code> لعرض الدليل.\n'
                '<code>فحص</code> — قياس سرعة الاستجابة ومدة التشغيل.'), Keyboard(rows)


async def edit_panel(message, text, keyboard, image=None):
    from helpers.notifications import cancel_decoration, schedule_decoration
    cancel_decoration(message)
    try:
        if message.photo:
            await message.edit_caption(caption=text, parse_mode=ParseMode.HTML, reply_markup=keyboard)
        else:
            await message.edit_text(text, parse_mode=ParseMode.HTML, reply_markup=keyboard, disable_web_page_preview=True)
    except MessageNotModified:
        pass
    if image:
        schedule_decoration(message, text, keyboard, image)


def track_card(track, position=0):
    return card(('♛ اختيار المطوّر' if track.get('is_owner') else 'تعمل الآن') if position == 0 else f'التالي في القائمة · {position:02d}',
                f"<blockquote><b>{escape(str(track['title'])[:150])}</b>\n"
                f"{escape(str(track['duration']))} · صوت</blockquote>\n"
                f"اختارها {escape(str(track['requested_by'])[:80])}")
