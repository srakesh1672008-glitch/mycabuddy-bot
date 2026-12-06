import os
from telegram.ext import ApplicationBuilder, CommandHandler
from config import BOT_TOKEN
from keep_alive import keep_alive

# Har feature apne folder se import
from features.start import start_handler
from features.mtp import mtp_handler
from features.rtp import rtp_handler
from features.notes import notes_handler
from features.syllabus import syllabus_handler
from features.test import test_handler
from features.doubt import doubt_text_handler
from features.announcement import announcement_handler
from features.admin import admin_handler, broadcast_handler, stats_handler

def main():
    # Website start - UptimeRobot ke liye
    keep_alive()
    print("Website running on port 8080 for UptimeRobot...")

    app = ApplicationBuilder().token(BOT_TOKEN).build()

    # Commands register - har command ka code alag folder me hai
    app.add_handler(CommandHandler("start", start_handler))
    app.add_handler(CommandHandler("mtp", mtp_handler))
    app.add_handler(CommandHandler("rtp", rtp_handler))
    app.add_handler(CommandHandler("notes", notes_handler))
    app.add_handler(CommandHandler("syllabus", syllabus_handler))
    app.add_handler(CommandHandler("test", test_handler))
    app.add_handler(CommandHandler("announcement", announcement_handler))
    app.add_handler(CommandHandler("admin", admin_handler))
    app.add_handler(CommandHandler("broadcast", broadcast_handler))
    app.add_handler(CommandHandler("stats", stats_handler))
    app.add_handler(CommandHandler("doubt", doubt_text_handler))

    print("CA Bot is starting...")
    app.run_polling()

if __name__ == "__main__":
    main()
