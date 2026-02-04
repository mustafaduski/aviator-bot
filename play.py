import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup, WebAppInfo
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# توکنا تە یا تایبەت
TOKEN = "8287119446:AAG-Dv-KsaYdDCIUG5wEhIJ-VPd6mL9Fr_Y"

# لینکێ پڕۆژەیێ تە ل سەر GitHub Pages (دێ پاشان دروست کەین)
# نوکە وەک نموونە ئەڤە دانایە
WEB_APP_URL = "https://mustafaduski.github.io/aviator-bot/"


logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO
)

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """فرێکرنا دوگمەیا یاریێ ب ئەنیمەیشن"""
    keyboard = [
        [
            InlineKeyboardButton(
                text="🚀 دەستپێکرنا یارییا Aviator (Animation)", 
                web_app=WebAppInfo(url=WEB_APP_URL)
            )
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    
    await update.message.reply_text(
        "بخێرهاتی بۆ یارییا پێشکەفتی یا Aviator! ✈️\n"
        "کلیک ل سەر دوگمەیا خوارێ بکە دا شاشەیا گرافیکی بۆ تە ڤەبیت:",
        reply_markup=reply_markup
    )

if __name__ == '__main__':
    app = ApplicationBuilder().token(TOKEN).build()
    
    app.add_handler(CommandHandler("start", start))
    
    print("--- بوتێ Aviator یێ گرافیکی دەستپێکر! 🚀 ---")
    app.run_polling()