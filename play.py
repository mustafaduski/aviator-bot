import random
import asyncio
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

# توکنا تە یا تایبەت
TOKEN = "8287119446:AAG-Dv-KsaYdDCIUG5wEhIJ-VPd6mL9Fr_Y"

# داتایێ خالێن یاریزانان (د ناڤ میمۆری دا)
user_wallets = {}

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_id = update.effective_user.id
    if user_id not in user_wallets:
        user_wallets[user_id] = 1000  # دەستپێک ب ١٠٠٠ خال
    
    await update.message.reply_text(
        f"🚀 بخێرهاتی بۆ یارییا Aviator!\n"
        f"💰 خالێن تە: {user_wallets[user_id]}\n"
        "بۆ دەستپێکرنێ کلیک ل 'Bet' بکە (Bet = 100).",
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Bet 100 💸", callback_data="start_game")]])
    )

async def run_game(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    user_id = query.from_user.id
    
    if user_wallets[user_id] < 100:
        await query.answer("خالێن تە بەس نینن! ❌", show_alert=True)
        return

    user_wallets[user_id] -= 100
    multiplier = 1.0
    # فڕۆکە ل ژمارەیەکی هەرەمەکی دکەڤیت (د ناڤبەرا 1.2 و 4.0)
    crash_point = round(random.uniform(1.2, 4.0), 2) 
    context.user_data[f"active_{user_id}"] = True
    
    msg = await query.edit_message_text(
        f"🚀 فڕۆکە بلند بوو...\n📈 جاران: 1.0x",
        reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Cash Out 💰", callback_data=f"cash_1.0")]])
    )

    while multiplier < crash_point:
        # ئەگەر یاریزانی Cash Out کربیت، یاری ڕادەوەستیت
        if not context.user_data.get(f"active_{user_id}"):
            return
            
        await asyncio.sleep(0.8) # خێراییا بلندبوونێ
        multiplier = round(multiplier + 0.2, 1)
        
        try:
            await msg.edit_text(
                f"🚀 فڕۆکە یا بلند دبیت...\n📈 جاران: {multiplier}x",
                reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(f"Cash Out ({int(100*multiplier)})", callback_data=f"cash_{multiplier}")]])
            )
        except:
            break

    # ئەگەر فڕۆکە کەفت و یاریزان هێ
