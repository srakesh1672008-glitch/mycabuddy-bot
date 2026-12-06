from flask import Flask
from threading import Thread
import os

app = Flask(__name__)

@app.route('/')
def home():
    return "CA Bot is Live! Rakesh Sharma Bot Working 24x7 - UptimeRobot OK"

@app.route('/ping')
def ping():
    return "Pong - Bot Alive"

def run():
    port = int(os.environ.get("PORT", 8080))
    app.run(host='0.0.0.0', port=port)

def keep_alive():
    t = Thread(target=run)
    t.daemon = True
    t.start()
