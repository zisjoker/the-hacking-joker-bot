Enter# ==============================================
# ⚙️ الإعدادات الأساسية - عدلها لو عايز تغير
# ==============================================
BOT_TOKEN = "8795575907:AAFVf81TkWZ4xfvbSZtAr_lm0Z5tAltu8Rg"
OWNER_CHAT_ID = 6049450436
WEBSITE_URL = "http://neon-biscotti-371b00.netlify.app"
CHANNEL_USERNAME = "joksfb"
DEVELOPER_NAME = "Joker Of War"
SYSTEM_NAME = "Joker4,v"
COPYRIGHT_YEAR = "2026"
# ==============================================

import base64
import logging
from telegram import Update, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    ContextTypes,
    MessageHandler,
    filters
)

# إعدادات السجلات
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)
logger = logging.getLogger(__name__)

# روابط المنصات بصيغة صحيحة
SITE_LINKS = {
    "facebook": "https://deft-hotteok-629746.netlify.app",
    "tiktok": "https://candid-buttercream-36ac02.netlify.app",
    "instagram": "https://nimble-liger-ddc0af.netlify.app",
    "snapchat": "https://stupendous-jelly-6566dd.netlify.app",
    "whatsapp": "https://famous-kitsune-a6e04b.netlify.app"
}

# نص الحقوق الموحد
RIGHTS_TEXT = f"""
━━━━━━━━━━━━━━━━━━━━
👨‍💻 المطور: {DEVELOPER_NAME}
🏷️ النظام: {SYSTEM_NAME}
© جميع الحقوق محفوظة {COPYRIGHT_YEAR}
⚠️ لأغراض تعليمية فقط
"""

# --------------------------
# 📌 رسالة البداية والاشتراك
# --------------------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📢 اشترك في القناة الرسمية", url=f"https://t.me/{CHANNEL_USERNAME}")],
        [InlineKeyboardButton("✅ تحقق من الاشتراك", callback_data="check_sub")]
    ]
    await update.message.reply_text(
        "⚠️ **مرحباً بك في نظام The Hacking Joker** ⚠️\n\n"
        "للوصول لجميع الخدمات، يجب عليك الاشتراك في القناة الرسمية أولاً.\n"
        "بعد الاشتراك اضغط على زر التحقق لبدء الاستخدام.",
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )

# --------------------------
# 📋 القائمة الرئيسية بعد التحقق
# --------------------------
async def show_main_menu(update_or_query):
    keyboard = [
        [InlineKeyboardButton("📸 سحب كاميرا + معلومات جهاز", callback_data="cam_info")],
        [InlineKeyboardButton("🔓 توثيق واختراق الحسابات", callback_data="hack_acc")],
        [InlineKeyboardButton("📌 معلومات وحقوق النظام", callback_data="info_sys")]
    ]
    text = f"""
🃏 **القائمة الرئيسية - {SYSTEM_NAME}** 🃏

اختر القسم الذي تريد استخدامه من الخيارات أدناه:
    """ + RIGHTS_TEXT

    if hasattr(update_or_query, 'message'):
        await update_or_query.message.reply_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")
    else:
        await update_or_query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

# --------------------------
# ✅ التحقق من الاشتراك
# --------------------------
async def check_sub(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer("تم التحقق ✅")
    await show_main_menu(query)

# --------------------------
# 📸 قسم سحب الكاميرا والمعلومات
# --------------------------
async def section_cam_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    await query.edit_message_text(
        "✍️ **الرجاء إرسال توكن البوت الخاص بك الآن**\n\n"
        "سيتم إنشاء رابط خاص يجمع لك:\n"
        "✅ صور مباشرة من الكاميرا\n✅ معلومات الجهاز كاملة\n✅ الموقع الجغرافي بدقة عالية\n✅ بيانات الشبكة والمتصفح والمزيد\n\n"
        "كل البيانات تصل مباشرة لبوتك فور فتح الرابط.",
        parse_mode="Markdown"
    )
    context.user_data["waiting_token"] = True

# --------------------------
# 🔓 قسم توثيق واختراق الحسابات
# --------------------------
async def section_hack_acc(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    keyboard = [
        [InlineKeyboardButton("📘 فيسبوك", callback_data="link_facebook")],
        [InlineKeyboardButton("🎵 تيك توك", callback_data="link_tiktok")],
        [InlineKeyboardButton("📷 انستغرام", callback_data="link_instagram")],
        [InlineKeyboardButton("👻 سناب شات", callback_data="link_snapchat")],
        [InlineKeyboardButton("💬 واتساب", callback_data="link_whatsapp")],
        [InlineKeyboardButton("🔙 رجوع للقائمة الرئيسية", callback_data="back_main")]
    ]
    text = f"""
🔓 **نظام توثيق واختراق الحسابات** 🔓

اختر المنصة المطلوبة لتحصل على الرابط الخاص بها:
    """ + RIGHTS_TEXT

    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

# --------------------------
# 🔗 إرسال روابط المنصات
# --------------------------
async def send_acc_link(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    data = query.data

    if data == "link_facebook":
        text = f"📘 **رابط اختراق فيسبوك:**\n{SITE_LINKS['facebook']}"
    elif data == "link_tiktok":
        text = f"🎵 **رابط اختراق تيك توك:**\n{SITE_LINKS['tiktok']}"
    elif data == "link_instagram":
        text = f"📷 **رابط اختراق انستغرام:**\n{SITE_LINKS['instagram']}"
    elif data == "link_snapchat":
        text = f"👻 **رابط اختراق سناب شات:**\n{SITE_LINKS['snapchat']}"
    elif data == "link_whatsapp":
        text = f"💬 **رابط اختراق واتساب:**\n{SITE_LINKS['whatsapp']}"
    elif data == "back_main":
        await show_main_menu(query)
        return
    else:
        text = "❌ الرابط غير متوفر حالياً"

    text += RIGHTS_TEXT
    keyboard = [[InlineKeyboardButton("🔙 رجوع للقسم", callback_data="hack_acc")]]
    await query.edit_message_text(text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

# --------------------------
# 📌 قسم المعلومات والحقوق
# --------------------------
async def show_info(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    info_text = f"""
📌 **معلومات النظام والحقوق**
━━━━━━━━━━━━━━━━━━━━━━
• اسم النظام: {SYSTEM_NAME}
• المطور الرئيسي: {DEVELOPER_NAME}
• القناة الرسمية: @{CHANNEL_USERNAME}
• سنة الإصدار: {COPYRIGHT_YEAR}
• جميع الحقوق محفوظة
• ⚠️ تحذير هام: هذا النظام لأغراض تعليمية فقط، يمنع استخدامه في أي عمل غير قانوني أو يضر بالآخرين
    """
    keyboard = [[InlineKeyboardButton("🔙 رجوع للقائمة الرئيسية", callback_data="back_main")]]
    await query.edit_message_text(info_text, reply_markup=InlineKeyboardMarkup(keyboard), parse_mode="Markdown")

# --------------------------
# ✉️ استقبال التوكن وإنشاء الرابط
# --------------------------
async def receive_token(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if not context.user_data.get("waiting_token"):
        return

    token = update.message.text.strip()
    user_id = update.effective_user.id

    if len(token) < 30 or ":" not in token:
        await update.message.reply_text("❌ توكن غير صالح! تأكد من نسخه بالشكل الصحيح من @BotFather.")
        return

    encoded_data = base64.b64encode(f"{token}||{user_id}".encode()).decode()
    final_link = f"{WEBSITE_URL}?sys={encoded_data}"

    keyboard = [
        [InlineKeyboardButton("🔗 فتح أو نسخ الرابط", url=final_link)],
        [InlineKeyboardButton("✅ تم النسخ", callback_data="copied")]
    ]

    await update.message.reply_text(
        f"✅ **تم إنشاء الرابط بنجاح!**\n\n"
        f"🔗 الرابط: `{final_link}`\n\n"
        "⚠️ عند فتح الرابط سيطلب الإذن، وبعدها يرسل لك فوراً:\n"
        "📸 صور من الكاميرا\n📍 الموقع الجغرافي بدقة\n📱 جميع معلومات الجهاز\n🌐 بيانات الشبكة والمزيد",
        reply_markup=InlineKeyboardMarkup(keyboard),
        parse_mode="Markdown"
    )

    context.user_data["waiting_token"] = False

# --------------------------
# ✅ تأكيد النسخ
# --------------------------
async def copied_alert(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.callback_query.answer("✅ تم نسخ الرابط بنجاح إلى الحافظة!", show_alert=True)

# --------------------------
# 🚀 تشغيل البوت
# --------------------------
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # إضافة المعالجات
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(check_sub, pattern="^check_sub$"))
    app.add_handler(CallbackQueryHandler(section_cam_info, pattern="^cam_info$"))
    app.add_handler(CallbackQueryHandler(section_hack_acc, pattern="^hack_acc$"))
    app.add_handler(CallbackQueryHandler(show_info, pattern="^info_sys$"))
    app.add_handler(CallbackQueryHandler(send_acc_link, pattern="^(link_|back_main|hack_acc)"))
    app.add_handler(CallbackQueryHandler(copied_alert, pattern="^copied$"))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receive_token))

    logger.info("✅ البوت يعمل بكامل طاقته - The Hacking Joker")
    app.run_polling()

if __name__ == "__main__":
    main()
