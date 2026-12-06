import os
from telegram.ext import ApplicationBuilder, CommandHandler

TOKEN = os.getenv("BOT_TOKEN")

async def start(update, context):
    await update.message.reply_text("Bot Live ✅\n/mtp - MTP\n/notes - Notes\n/test - Test")

async def mtp(update, context):
    await update.message.reply_text("MTP: https://www.icai.org/post/mtp")

async def notes(update, context):
    await update.message.reply_text("Notes: Law, Audit, Tax")

app = ApplicationBuilder().token(TOKEN).build()
app.add_handler(CommandHandler("start", start))
app.add_handler(CommandHandler("mtp", mtp))
app.add_handler(CommandHandler("notes", notes))

print("Bot Started")
app.run_polling()
