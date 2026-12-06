import os
from flask import Flask
from threading import Thread
from telegram.ext import ApplicationBuilder, CommandHandler

TOKEN = os.getenv("BOT_TOKEN")

# Website for UptimeRobot
web = Flask(__name__)
@web.route('/')
def home(): return "CA Bot Live - OK"
@web.route('/ping')
def ping(): return "Pong"

def run_web():
    port = int(os.environ.get("PORT", 10000))
    web.run(host='0.0.0.0', port=port)

Thread(target=run_web, daemon=True).start()

# Bot Commands
async def start(update, context):
    await update.message.reply_text("✅ Bot Live hai! /mtp /notes /test")

async def mtp(update, context):
    await update.message.reply_text("📘 MTP yaha milega: icai.org")

async def notes(update, context):
    await update.message.reply_text("📝 Notes: Law, Audit, Tax")

def main():
    print("Starting Bot...")
    app = ApplicationBuilder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("mtp", mtp))
    app.add_handler(CommandHandler("notes", notes))
    app.run_polling()

if __name__ == "__main__":
    main()
