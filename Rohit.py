import requests
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, MessageHandler, ContextTypes, filters

BOT_TOKEN = "8743373994:AAFqLYGWdg420nj6cMhFZPDHU3WAK13J2mc"
API_URL = "https://nitin-apis-update-birthday-spacial.vercel.app/api?type=number&search="

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("📱 Number bhejo (10 digit)")

async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    number = update.message.text.strip()

    if not number.isdigit():
        await update.message.reply_text("❌ Valid number bhejo")
        return

    await update.message.reply_text("⏳ Fetching...")

    try:
        url = API_URL + number
        res = requests.get(url, timeout=10)

        if res.status_code != 200:
            await update.message.reply_text("❌ API Error / Down")
            return

        # 👉 JSON नहीं, text लो
        result = res.text

        await update.message.reply_text(f"📊 Result:\n\n{result}")

    except requests.exceptions.Timeout:
        await update.message.reply_text("⏰ API Timeout")
    except Exception as e:
        await update.message.reply_text("❌ Error aaya")
        print(e)

def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message))

    print("Bot Running...")
    app.run_polling()

if __name__ == "__main__":
    main()