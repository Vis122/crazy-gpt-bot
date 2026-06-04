import os
from google import genai

from telegram import Update
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

# ==========================
# YOUR TOKENS
# ==========================

TOKEN = os.getenv("TOKEN")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Gemini Client
client = genai.Client(api_key=GEMINI_API_KEY)

# ==========================
# /start command
# ==========================

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Hello 👋 I am your Education Bot 🚀 Ask me anything!"
    )

# ==========================
# Message Handler
# ==========================

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):

    user_text = update.message.text

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=user_text
        )

        answer = response.text

    except Exception as e:
        print("ERROR:", e)
        answer = "Sorry, I encountered an error."

    await update.message.reply_text(answer)

# ==========================
# Bot Setup
# ==========================

app = ApplicationBuilder().token(TOKEN).build()

app.add_handler(CommandHandler("start", start))
app.add_handler(
    MessageHandler(filters.TEXT & ~filters.COMMAND, reply)
)

print("Bot is running...")

app.run_polling()