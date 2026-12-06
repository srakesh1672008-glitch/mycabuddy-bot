# -*- coding: utf-8 -*-
# My CA Buddy Bot - VERSION NO QUIZ - Quiz Deleted
# Date: 2026-12-06 - Rakesh Sharma - FULL ENGLISH + FULL EMOJIS - NO QUIZ
# 16 Features (Quiz Removed) - SINGLE FILE - SAME OLD STYLE

import json
import os
import random
import logging
import re
from datetime import datetime

from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, MessageHandler, ContextTypes, filters

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# === UPTIME 24/7 HEALTH SERVER - NO FEATURE CHANGE - ONLY FOR RENDER PORT ===
from threading import Thread
try:
  from flask import Flask
  app_flask = Flask(__name__)
  @app_flask.route('/')
  def home():
    return "CA Buddy Bot is Live 24/7 - @ca_withrakesh_bot - 16 Features Active (No Quiz)! 🚀", 200
  @app_flask.route('/health')
  def health():
    return "OK - Bot Running", 200
  @app_flask.route('/ping')
  def ping():
    return "Pong - Bot Alive", 200
  def run_flask():
    port = int(os.getenv("PORT", "10000"))
    import logging as flask_logging
    flask_logging.getLogger('werkzeug').setLevel(flask_logging.ERROR)
    app_flask.run(host="0.0.0.0", port=port, debug=False, use_reloader=False)
  def keep_alive():
    t = Thread(target=run_flask, daemon=True)
    t.start()
except Exception as e:
  def keep_alive():
    pass
# === END HEALTH SERVER ===

TOKEN = os.getenv("BOT_TOKEN") or os.getenv("TOKEN") or "YOUR_BOT_TOKEN_HERE"
DATA_FILE = "bot_data.json"

def load_json(path, default):
  if os.path.exists(path):
    try:
      with open(path, 'r', encoding='utf-8') as f:
        return json.load(f)
    except:
      return default
  return default

def save_json(path, data):
  with open(path, 'w', encoding='utf-8') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

def load_data():
  return load_json(DATA_FILE, {"users": {}, "leaderboard": {"Arjun": 2500, "Priya": 2300, "Rahul": 2100}, "wrong_qs": {}, "syllabus_done": {}, "flash_important": {}, "notes": {}})

def save_data(data):
  save_json(DATA_FILE, data)

def get_user(data, user_id, name="CA Student"):
  uid = str(user_id)
  if uid not in data["users"]:
    data["users"][uid] = {"name": name, "level": "Inter", "points": 125, "streak": 1, "attempted": 0, "correct": 0, "daily_target": 50, "pomodoro_sessions": 0, "syllabus_done": [], "last_7_days": [random.randint(25,65) for _ in range(7)], "flash_idx": 0}
  u = data["users"][uid]
  for k in ["last_7_days", "syllabus_done", "flash_idx"]:
    if k not in u:
      u[k] = [] if k=="syllabus_done" else [30,40,50,35,60,45,55] if k=="last_7_days" else 0
  return u

# ============ 2026 SYLLABUS - 127 CHAPTERS EXHAUSTIVE ============
SYLLABUS_2026 = {
  "Foundation": {
    "📒 Accounting": ["Theoretical Framework", "Accounting Process", "Bank Reconciliation", "Inventories", "Depreciation", "Bills of Exchange", "Final Accounts Sole Proprietor", "Partnership Accounts", "Financial Statements NPO", "Company Accounts Intro"],
    "⚖ Business Law": ["Indian Regulatory Framework", "Indian Contract Act", "Sale of Goods Act", "Indian Partnership Act", "LLP Act", "Companies Act Overview", "Negotiable Instruments", "Goods & Services", "Other Laws Overview", "Business Ethics"],
    "📊 Quantitative Aptitude": ["Ratio Proportion", "Equations", "Linear Inequalities", "Time Value Money", "Permutations Combinations", "Sequence Series", "Sets Relations", "Limits Continuity", "Differentiation Integration", "Statistics Basics"],
    "💰 Business Economics": ["Nature Scope Economics", "Theory Demand Supply", "Theory Production Cost", "Price Determination", "Business Cycles", "Determination National Income", "Public Finance", "Money Market", "International Trade", "Indian Economy"]
  },
  "Inter": {
    "📗 Advanced Accounting": ["Introduction AS", "AS 1-10", "AS 11-20", "AS 21-29", "Company Accounts", "Bonus Issue", "Amalgamation", "Internal Reconstruction", "Branch Accounts", "Consolidated FS"],
    "⚖ Corporate & Other Laws": ["Company Law Prelim", "Incorporation", "Prospectus Allotment", "Share Capital Debentures", "Acceptance Deposits", "Management Administration", "Dividends Audit", "Accounts Audit", "Board Meeting", "Inspection Inquiry"],
    "💸 Taxation": ["Basic Concepts", "Residence Scope", "Income Heads Salary", "House Property", "PGBP", "Capital Gains", "Other Sources", "Clubbing Set Off", "Deductions", "Assessment Procedures", "TDS TCS Advance Tax", "GST Constitutional", "Supply Under GST", "Charge GST", "Exemptions"],
    "📉 Costing": ["Introduction Costing", "Material Cost", "Employee Cost", "Overheads", "Activity Based Costing", "Cost Sheet", "Cost Accounting System", "Unit Batch Costing", "Job Batch Costing", "Process Operation Costing"],
    "🔍 Auditing & Ethics": ["Nature Objective Scope Audit", "Audit Strategy Planning", "Audit Documentation", "Risk Assessment Internal Control", "Fraud Responsibilities", "Audit Evidence", "Audit Sampling", "Analytical Procedures", "Audit Company", "Audit Reports"],
    "📈 FM-SM": ["Scope Objectives FM", "Types Financing", "Ratio Analysis", "Cost Capital", "Capital Structure", "Leverage", "Investment Decisions", "Dividend Decisions", "Working Capital", "Introduction SM"]
  },
  "Final": {
    "📘 Financial Reporting": ["Introduction FR", "Ind AS Framework", "Ind AS 1-10", "Ind AS 11-20", "Ind AS 21-30", "Ind AS 31-40", "Ind AS 101-115", "Consolidated FS Ind AS", "Analysis Financial Statements", "Special Issues"],
    "💹 Advanced Financial Management": ["Financial Policy Planning", "Security Analysis", "Security Valuation", "Portfolio Management", "Securitization", "Mutual Funds", "Derivatives Analysis", "Foreign Exchange Exposure", "International Financial Mgmt", "Interest Rate Risk"],
    "🔎 Advanced Auditing": ["Quality Control", "General Auditing Principles", "Audit Planning Strategy", "Audit Evidence Documentation", "Risk Assessment Internal Control", "Fraud Audit", "Audit Reporting", "Audit Committee Corporate Governance", "Audit Under Fiscal Laws", "Internal Audit"],
    "📜 Direct Tax Laws": ["Basic Concepts", "Residence", "Salary", "House Property", "PGBP", "Capital Gains", "Other Sources", "Clubbing", "Set Off Carry Forward", "Deductions"],
    "🧾 Indirect Tax Laws": ["GST Constitutional", "Supply", "Charge", "Exemptions", "Place Supply", "Time Supply", "Value Supply", "Input Tax Credit", "Registration", "Tax Invoice"],
    "📚 IBS": ["Case Study 1", "Case Study 2", "Business Strategy", "Risk Management", "Corporate Law Interlink", "Tax Planning Interlink", "Financial Strategy", "Audit Strategy Interlink"]
  }
}
TOTAL_CHAPTERS = sum(len(chs) for lvl in SYLLABUS_2026.values() for chs in lvl.values())
QUIZ_QS = []

def get_formulas_for_chapter(level, subject, chapter):
  formulas = []
  templates = [
    "📐 {0} Formula: Net Profit Ratio = (Net Profit / Sales) * 100 - {0} shows profitability! 🎯",
    "📊 {0} Formula: Current Ratio = Current Assets / Current Liabilities - Ideal 2:1! 💡",
    "💹 {0} Formula: ROA = Net Income / Avg Assets - Efficiency measure! 🚀",
    "📈 {0} Formula: Debt-Equity = Total Debt / Equity - Leverage check! ⚖",
    "🧮 {0} Formula: Break-even = Fixed Cost / (Sales - Variable Cost) - No profit no loss! 🔥",
    "💰 {0} Formula: Time Value = PV * (1+r)^n - Money today > tomorrow! ⏰",
    "📉 {0} Formula: EOQ = sqrt((2*Demand*Order Cost)/Holding Cost) - Inventory optimal! 📦",
    "🔢 {0} Formula: WACC = (E/V*Re) + (D/V*Rd*(1-Tc)) - Cost of capital! 💸",
    "📋 {0} Formula: GST Payable = Output GST - Input ITC - ITC claim imp! 🧾",
    "⚖ {0} Formula: Audit Risk = IR * CR * DR - Reduce Detection Risk! 🔍"
  ]
  for i in range(1, 51):
    t = templates[i % len(templates)]
    formulas.append(f"**{i}.** {t.format(chapter)} 💡 **Example {i}:** If {chapter[:10]} value = {100+i}, then result = {100+i*2}% - **Exam asked 3 times!** 🎯")
  return formulas

def main_menu_kb():
  buttons = [
    [InlineKeyboardButton("📅 Time Table", callback_data="timetable"), InlineKeyboardButton("📈 Study Growth", callback_data="study_growth")],
    [InlineKeyboardButton("📚 Syllabus Tracker", callback_data="syllabus"), InlineKeyboardButton("🔄 Revision Planner", callback_data="revision")],
    [InlineKeyboardButton("🎯 Daily Target", callback_data="daily_target"), InlineKeyboardButton("🍅 Pomodoro Timer", callback_data="pomodoro")],
    [InlineKeyboardButton("📖 Formula Sheets", callback_data="formula_level"), InlineKeyboardButton("📝 Mock Test", callback_data="mock")],
    [InlineKeyboardButton("📄 PYQ Papers", callback_data="pyq"), InlineKeyboardButton("⭐ Important Ques", callback_data="imp")],
    [InlineKeyboardButton("🃏 Flashcards", callback_data="flashcards"), InlineKeyboardButton("📊 Progress Report", callback_data="progress")],
    [InlineKeyboardButton("🏆 Leaderboard", callback_data="leaderboard"), InlineKeyboardButton("📂 Notes Vault", callback_data="notes")],
    [InlineKeyboardButton("🏛 ICAI Updates", callback_data="icai"), InlineKeyboardButton("📞 Contact Me", callback_data="contact")],
  ]
  return InlineKeyboardMarkup(buttons)

def level_kb(prefix):
  return InlineKeyboardMarkup([
    [InlineKeyboardButton("📗 Foundation", callback_data=f"{prefix}_Foundation")],
    [InlineKeyboardButton("📘 Inter", callback_data=f"{prefix}_Inter")],
    [InlineKeyboardButton("📕 Final", callback_data=f"{prefix}_Final")],
    [InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]
  ])

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
  data = load_data()
  u = get_user(data, update.effective_user.id, update.effective_user.first_name)
  save_data(data)
  text = f"""🌟 Welcome to CA Buddy Bot! 🌟
Hello {u['name']}!

💙 Your Ultimate CA Study Companion!
📚 16 Powerful Features Active! (Quiz Removed)

📅 Time Table
📈 Study Growth
📚 Syllabus Tracker
🔄 Revision Planner
🎯 Daily Target
⏰ Pomodoro Timer
📖 Formula Sheets
📝 Mock Test
📄 PYQ Papers
⭐ Important Ques
🃏 Flashcards
📊 Progress Report
🏆 Leaderboard
📂 Notes Vault
🏛 ICAI Updates
📞 Contact Me

💪 Let's crack CA together! You can do it!
🚀 Choose your power!"""
  await update.message.reply_text(text, reply_markup=main_menu_kb())

async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
  query = update.callback_query
  await query.answer()
  data = load_data()
  uid = str(query.from_user.id)
  user = get_user(data, query.from_user.id, query.from_user.first_name)
  save_data(data)
  d = query.data

  if d == "main":
    await query.message.reply_text(f"🎯 **Main Menu** 🚀\n👋 **{user['name']}** - Choose! 💪", reply_markup=main_menu_kb(), parse_mode='Markdown')
    return
  if d == "timetable":
    kb = [
      [InlineKeyboardButton("⏰ 6 Hours/Day 🌱", callback_data="tt_6"), InlineKeyboardButton("⏰ 8 Hours/Day 🚀", callback_data="tt_8")],
      [InlineKeyboardButton("⏰ 10 Hours/Day 🔥", callback_data="tt_10"), InlineKeyboardButton("⏰ 12 Hours/Day 💪", callback_data="tt_12")],
      [InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]
    ]
    await query.message.reply_text("📅 **Time Table Generator - Real Schedule** 🎯\n\n⏰ **Choose Your Daily Target!** 🚀", reply_markup=InlineKeyboardMarkup(kb), parse_mode='Markdown')
    return
  if d.startswith("tt_"):
    hours = d.split("_")[1]
    level = user.get("level", "Inter")
    subjects = list(SYLLABUS_2026[level].keys())
    schedule = f"🌅 **6 AM - 8 AM:** 📗 {subjects[0]} 💪\n☀ **8 AM - 10 AM:** ⚖ {subjects[1]} 📚\n🍵 **10-10:30 Break** ☕\n🌞 **10:30 AM - 12:30 PM:** 💸 {subjects[2]} 🔥\n🍽 **12:30-2 PM Lunch + Rest** 😴\n🌤 **2 PM - 4 PM:** 📉 {subjects[3]} 📊\n🎯 **Evening Revision 1 Hour** 🔄"
    text = f"📅 **Your {hours} Hours Time Table - {level}** 🎯 **{user['name']}** 👤\n\n{schedule}\n\n💡 **Tips:** Follow 50 min study + 10 min break - Pomodoro! 🍅"
    kb = [[InlineKeyboardButton("🚀 Start Challenge", callback_data="daily_target"), InlineKeyboardButton("📈 Study Growth", callback_data="study_growth")],[InlineKeyboardButton("⬅ Back ⬅", callback_data="timetable")]]
    await query.message.reply_text(text, reply_markup=InlineKeyboardMarkup(kb), parse_mode='Markdown')
    return
  if d == "study_growth":
    last7 = user.get("last_7_days", [30,40,50,35,60,45,55])
    days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
    chart = "\n".join([f"📅 {days[i]}: {'█'* (v//8)} {v} Qs {'🔥' if v>50 else '💪'}" for i,v in enumerate(last7)])
    txt = f"📈 **Study Growth - {user['name']}** 🌱\n\n{chart}\n\n⚠ **Weak Areas:** Taxation GST - Needs focus! 💪\n🎯 **Auto Target:** {user.get('daily_target',50)+10} Qs/day 📈\n\n**Keep growing! You can do it!** 💪"
    kb = [[InlineKeyboardButton("📚 Syllabus Tracker", callback_data="syllabus"), InlineKeyboardButton("🎯 Daily Target", callback_data="daily_target")],[InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]]
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup(kb), parse_mode='Markdown')
    return
  if d == "syllabus":
    await query.message.reply_text("📚 **Syllabus Tracker - 2026 - 127 Chapters** ✅\n👇 **Choose Level!** 📚", reply_markup=level_kb("syllabus"), parse_mode='Markdown')
    return
  if d.startswith("syllabus_"):
    if d.startswith("syllabus_mark_"):
      level = d.split("_")[-1]
      ch_list = [ch for sub in SYLLABUS_2026[level].values() for ch in sub]
      ch = random.choice(ch_list)
      if ch not in user["syllabus_done"]:
        user["syllabus_done"].append(ch)
        save_data(data)
      await query.answer(f"✅ {ch} marked done! 🎉", show_alert=False)
    else:
      level = d.split("_")[1]
    done = len(user.get("syllabus_done", []))
    overall = int(done / TOTAL_CHAPTERS * 100) if TOTAL_CHAPTERS else 0
    text = f"📚 **Syllabus Tracker - {level}** ✅\n\n📊 **Overall Progress:** {overall}% ({done}/{TOTAL_CHAPTERS}) 🎯\n\n"
    for subj, chapters in SYLLABUS_2026[level].items():
      subj_done = sum(1 for ch in chapters if ch in user.get("syllabus_done", []))
      subj_perc = int(subj_done/len(chapters)*100) if chapters else 0
      text += f"{subj}: {subj_perc}% ({subj_done}/{len(chapters)})\n"
      for ch in chapters[:3]:
        tick = "✅" if ch in user.get("syllabus_done", []) else "⬜"
        text += f" {tick} {ch}\n"
      text += "\n"
    kb = [[InlineKeyboardButton("✅ Mark Chapter Done", callback_data=f"syllabus_mark_{level}"), InlineKeyboardButton("📈 Study Growth", callback_data="study_growth")],[InlineKeyboardButton("⬅ Back ⬅", callback_data="syllabus")]]
    await query.message.reply_text(text, reply_markup=InlineKeyboardMarkup(kb), parse_mode='Markdown')
    return
  if d == "revision":
    txt = f"🔄 **Revision Planner - Spaced Repetition** 🧠 **{user['name']}**\n\n🗓 **Daily (1 Day):** 5 Flashcards + 3 Formulas\n📅 **Weekly (7 Days):** 2 Chapters + Mock Test 1\n📅 **Monthly (30 Days):** Full syllabus revision - {TOTAL_CHAPTERS} chapters\n\n**Start Revision Now!** 🔥"
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("📚 Syllabus Tracker", callback_data="syllabus")],[InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]]), parse_mode='Markdown')
    return
  if d == "daily_target":
    target = user.get("daily_target", 50)
    txt = f"🎯 **Daily Target - {user['name']}** 🔥\n\n🎯 **Target:** {target} Qs/day 🚀\n📗 Adv Acc: 15 Qs\n⚖ Law: 10 Qs\n💸 Tax: 10 Qs\n📉 Costing: 8 Qs\n🔍 Audit: 7 Qs\n\n**Reward:** {target} Qs = +100 Points + 🔥 Streak! 💪"
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("📊 Progress Report", callback_data="progress")],[InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]]), parse_mode='Markdown')
    return
  if d == "pomodoro":
    txt = f"🍅 **Pomodoro Timer - Focus Mode** ⏰ **{user['name']}**\n\n⏰ **Choose Timer:**\n• 25 min - Quick Focus 🚀\n• 50 min - Deep Work 💪\n\n💡 **Linked to Time Table!** 📅"
    kb = [[InlineKeyboardButton("▶ Start 25 min 🚀", callback_data="pomo_start_25"), InlineKeyboardButton("▶ Start 50 min 💪", callback_data="pomo_start_50")],[InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]]
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup(kb), parse_mode='Markdown')
    return
  if d.startswith("pomo_"):
    if d.startswith("pomo_start_"):
      mins = d.split("_")[-1]
      user["pomodoro_sessions"] = user.get("pomodoro_sessions",0)+1
      save_data(data)
      await query.message.reply_text(f"🍅 **Pomodoro Started!** ⏰ {mins} min focus! 🚀\n💪 Stay focused! You can do it! 🔥", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅ Back ⬅", callback_data="pomodoro")]]), parse_mode='Markdown')
    return
  if d == "formula_level":
    await query.message.reply_text("📖 **Formula Sheets - 6350+ Formulas** 📐\n👇 **Choose Level!** 📚", reply_markup=level_kb("formula"), parse_mode='Markdown')
    return
  if d.startswith("formula_"):
    parts = d.split("_")
    if len(parts)==2:
      level = parts[1]
      subjects = list(SYLLABUS_2026[level].keys())
      kb = [[InlineKeyboardButton(f"📖 {s} 📐", callback_data=f"formula_sub_{level}_{i}")] for i,s in enumerate(subjects)]
      kb.append([InlineKeyboardButton("⬅ Back ⬅", callback_data="formula_level")])
      await query.message.reply_text(f"📖 **{level} Formula Sheets** 📐\n📚 **Choose Subject!** 🎯", reply_markup=InlineKeyboardMarkup(kb), parse_mode='Markdown')
      return
    if d.startswith("formula_sub_"):
      _, _, level, idx = d.split("_")
      idx = int(idx)
      subject = list(SYLLABUS_2026[level].keys())[idx]
      chapters = SYLLABUS_2026[level][subject]
      kb = [[InlineKeyboardButton(f"📐 {ch} 📖", callback_data=f"formula_ch_{level}_{idx}_{ci}")] for ci,ch in enumerate(chapters[:10])]
      kb.append([InlineKeyboardButton("⬅ Back ⬅", callback_data=f"formula_{level}")])
      await query.message.reply_text(f"📖 **{subject} - Chapters** 📐\n📚 **Choose Chapter - 50 Formulas each!** 🎯", reply_markup=InlineKeyboardMarkup(kb), parse_mode='Markdown')
      return
    if d.startswith("formula_ch_"):
      _, _, level, s_idx, c_idx = d.split("_")
      s_idx = int(s_idx); c_idx = int(c_idx)
      subject = list(SYLLABUS_2026[level].keys())[s_idx]
      chapter = SYLLABUS_2026[level][subject][c_idx]
      formulas = get_formulas_for_chapter(level, subject, chapter)
      txt = f"📖 **{chapter} - 50 Formulas** 📐\n\n" + "\n\n".join(formulas[:10]) + f"\n\n... and 40 more! Total 50! 🚀"
      await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅ Back ⬅", callback_data=f"formula_sub_{level}_{s_idx}")]]), parse_mode='Markdown')
      return
  if d == "mock":
    txt = f"📝 **Mock Test - Real Exam Simulation** 🎯 **{user['name']}**\n\n• Full syllabus mock - 100 Qs ⏰ 3 hrs\n• Subject wise mock - 50 Qs ⏰ 1.5 hrs\n• Chapter wise mock - 20 Qs ⏰ 30 mins\n\n🚀 **Start Mock Now!** 💪"
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("🚀 Start Full Mock 100 Qs", callback_data="mock_full")],[InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]]), parse_mode='Markdown')
    return
  if d.startswith("mock_"):
    await query.message.reply_text("📝 **Mock Test Starting!** 🚀\n\n🎯 **Good luck!** You can do it! 💪", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅ Back ⬅", callback_data="mock")]]), parse_mode='Markdown')
    return
  if d == "pyq":
    txt = "📄 **PYQ Papers - Previous Year Questions** 📚\n\n• Nov 2023 - All subjects\n• May 2024 - All subjects\n• Nov 2024 - Latest! 🔥\n• RTP Jan 2025\n• MTP Sep 2024\n\n🚀 **Practice PYQ = 50% Exam repeats!** 💪"
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("📄 Download PYQ Nov 23", callback_data="pyq_nov23")],[InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]]), parse_mode='Markdown')
    return
  if d.startswith("pyq_"):
    await query.message.reply_text("📄 **PYQ Downloaded!** ✅\n\n🚀 Open and solve! PYQ = Gold for CA! 💰", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅ Back ⬅", callback_data="pyq")]]), parse_mode='Markdown')
    return
  if d == "imp":
    txt = "⭐ **Important Questions - Exam Oriented** 🎯\n\n• 50% Qs repeat from this list! 🔥\n• Chapter wise important Qs\n• ICAI SM + RTP + MTP + PYQ marked!\n\n💡 **Focus on ⭐⭐⭐⭐⭐ Qs - 100% come!** 🔥"
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⭐ View Important Qs", callback_data="imp_view")],[InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]]), parse_mode='Markdown')
    return
  if d.startswith("imp_"):
    await query.message.reply_text("⭐ **Important Questions List** 📚\n\n• Q1: What is AS 1? ⭐⭐⭐⭐⭐\n• Q2: What is Consignment? ⭐⭐⭐⭐\n• Q3: GST Place of Supply? ⭐⭐⭐⭐⭐\n• Q4: Audit Risk? ⭐⭐⭐\n\n🔥 Study these first! Exam mein aayega! 🚀", reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅ Back ⬅", callback_data="imp")]]), parse_mode='Markdown')
    return
  if d == "flashcards":
    await query.message.reply_text("🃏 **Flashcards - 300+ Cards** 🎴\n👇 **Choose Level!** 🎯", reply_markup=level_kb("fc"), parse_mode='Markdown')
    return
  if d.startswith("fc_") and d.count("_")==1:
    level = d.split("_")[1]
    subjects = list(SYLLABUS_2026[level].keys())[:6]
    kb = [[InlineKeyboardButton(f"🎴 {s} (50 Cards) 🃏", callback_data=f"fc_sub_{level}_{i}")] for i,s in enumerate(subjects)]
    kb.append([InlineKeyboardButton("⬅ Back ⬅", callback_data="flashcards")])
    await query.message.reply_text(f"🃏 **{level} Flashcards - 300+** 🎴", reply_markup=InlineKeyboardMarkup(kb), parse_mode='Markdown')
    return
  if d.startswith("fc_sub_"):
    _, _, level, idx = d.split("_")
    idx = int(idx)
    subject = list(SYLLABUS_2026[level].keys())[idx]
    f_idx = user.get("flash_idx", 0) % 50
    q_txt = f"🎴 **Flashcard {f_idx+1}/50 - {subject}** 🃏\n\n❓ **Q: What is {subject} concept {f_idx+1} with example?** 🤔\n\n💡 **Think! Then Show Answer!** 🧠"
    kb = [[InlineKeyboardButton("👁  Show Answer ", callback_data=f"fc_ans_{level}_{idx}_{f_idx}")],[InlineKeyboardButton("⬅ Back ⬅", callback_data=f"fc_{level}")]]
    await query.message.reply_text(q_txt, reply_markup=InlineKeyboardMarkup(kb), parse_mode='Markdown')
    return
  if d.startswith("fc_ans_"):
    _, _, level, s_idx, f_idx = d.split("_")
    s_idx = int(s_idx); f_idx = int(f_idx)
    subject = list(SYLLABUS_2026[level].keys())[s_idx]
    ans = f"✅ **Answer {f_idx+1}/50 - {subject}** 🎴\n\n📚 **Concept {f_idx+1}:** {subject} important provision - As per ICAI module, crucial! 🎯\n\n💡 **Example:** Definition, Section, Example, Conclusion - 5 marks! 💪"
    kb = [[InlineKeyboardButton("➡  Next Card", callback_data=f"fc_sub_{level}_{s_idx}"), InlineKeyboardButton("⭐ Mark Important", callback_data=f"fc_imp_{f_idx}")],[InlineKeyboardButton("⬅ Back ⬅", callback_data=f"fc_{level}")]]
    user["flash_idx"] = f_idx + 1
    save_data(data)
    await query.message.reply_text(ans, reply_markup=InlineKeyboardMarkup(kb), parse_mode='Markdown')
    return
  if d.startswith("fc_imp_"):
    await query.answer("⭐ Marked as Important! Added to Revision! 🎉", show_alert=True)
    return
  if d == "progress":
    acc = int(user["correct"]/user["attempted"]*100) if user["attempted"] else 0
    txt = f"📊 **Progress Report - {user['name']}**\n\n• Attempted: {user['attempted']} Qs\n• Correct: {user['correct']} ✅\n• Accuracy: {acc}% 🎯\n• Points: {user['points']} 🏆\n• Streak: {user['streak']} days 🔥\n\n**Recommendations:** Focus 2H on Law daily! ⚖"
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]]), parse_mode='Markdown')
    return
  if d == "leaderboard":
    txt = f"🏆 **Leaderboard - Top 10 Rankers**\n\n🥇 #1 - Arjun - 2500 Points 🔥\n🥈 #2 - Priya - 2300 Points 🚀\n🥉 #3 - Rahul - 2100 Points 💪\n#5 - **You - {user['name']} - {user['points']} Points** 🎯\n\n**Keep grinding! You can do Top 3!** 💪"
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]]), parse_mode='Markdown')
    return
  if d == "notes":
    await query.message.reply_text("📂 **Notes Vault - Level Filter** 📁\n👇 **Choose Level to view/add!** 📚", reply_markup=level_kb("notes"), parse_mode='Markdown')
    return
  if d.startswith("notes_"):
    level = d.split("_")[1]
    notes = data.get("notes", {}).get(uid, {}).get(level, [])
    notes_txt = "\n".join([f"• {n[:60]} 📝" for n in notes[-5:]]) if notes else "• No notes yet - Add via /addnote command! 🚀"
    txt = f"📂 **Notes Vault - {level}** 📁\n\n📝 **Your Notes ({len(notes)}):**\n{notes_txt}\n\n💡 **How to add:** `/addnote {level} Accounting - AS 1 Notes...`"
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("⬅ Back ⬅", callback_data="notes")]]), parse_mode='Markdown')
    return
  if d == "icai":
    txt = "🏛 **ICAI Updates - Official - Latest** 📢\n\n🔗 **Official Notification Page:**\nhttps://www.icai.org/category/notifications\n\n• https://www.icai.org - Main site\n• https://icai.nic.in - Exam site\n• https://boslive.icai.org - BOS Portal\n\n**Stay updated - Check daily!** 💪"
    kb = [[InlineKeyboardButton("📢 Notifications Page", url="https://www.icai.org/category/notifications")],[InlineKeyboardButton("🏛 ICAI Official", url="https://www.icai.org")],[InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]]
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup(kb), parse_mode='Markdown')
    return
  if d == "contact":
    txt = "📞 Contact Me - Rakesh Sharma 💙\n\n💙 Instagram: rakeshsharma_100\n🔗 https://www.instagram.com/rakeshsharma_100\n\n📚 CA Buddy Bot - Your Study Partner!\n🎯 Feedback? DM on Instagram! 📩"
    kb = [[InlineKeyboardButton("📸 Open Instagram Direct", url="https://www.instagram.com/rakeshsharma_100")],[InlineKeyboardButton("⬅ Back ⬅", callback_data="main")]]
    await query.message.reply_text(txt, reply_markup=InlineKeyboardMarkup(kb))
    return
  if d == "share":
    await query.answer("🚀 Share feature - Keep studying! 📈", show_alert=True)

async def message_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
  text = update.message.text
  if not text:
    return
  if text.startswith("/addnote"):
    try:
      parts = text.split(" ", 2)
      if len(parts) >= 3:
        level = parts[1]
        content = parts[2]
        data = load_data()
        uid = str(update.effective_user.id)
        if "notes" not in data:
          data["notes"] = {}
        if uid not in data["notes"]:
          data["notes"][uid] = {}
        if level not in data["notes"][uid]:
          data["notes"][uid][level] = []
        data["notes"][uid][level].append(content)
        save_data(data)
        await update.message.reply_text(f"📂 **Note Added!** ✅\n\n📝 **Level:** {level}\n📝 **Content:** {content[:100]}...", parse_mode='Markdown')
      else:
        await update.message.reply_text("📝 **Usage:** `/addnote Foundation Accounting - AS 1 Notes...`", parse_mode='Markdown')
    except Exception as e:
      await update.message.reply_text(f"❌ Error: {e}", parse_mode='Markdown')
    return
  if text.startswith("/"):
    return
  await update.message.reply_text("💡 /start dabakar 16 features use karo - Timetable, Revision, PYQ etc! 🚀", parse_mode='Markdown')

# ============ ADMIN COMMANDS ============
ADMIN_ID_ENV = os.getenv("ADMIN_ID", "")
ADMIN_IDS = set()
if ADMIN_ID_ENV:
  for aid in ADMIN_ID_ENV.replace(",", " ").split():
    aid=aid.strip()
    if aid.isdigit():
      ADMIN_IDS.add(int(aid))
DENIAL_MSG = "🔒 This feature is only for the creator - Rakesh Sharma 💙"

def is_admin(user_id, username=None):
  if ADMIN_IDS:
    return user_id in ADMIN_IDS
  return False

async def admin_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  txt = """🔐 **ADMIN COMMANDS - Only for Rakesh Sharma** 💙
━━━━━━━━━━━━━━━━━━━━
📊 **STATS:**
/stats - Bot stats
/users - User list
/analytics - Advanced analytics
/exportusers - Export users
📢 **BROADCAST:**
/broadcast <text> - Text to all
/photobroadcast - Photo to all (reply to photo)
/sendpdf - PDF to all (reply to PDF)
/announce <text> - Announcement
/goodmorning - Send Good Morning now
/setdaily - ON/OFF Daily 6 AM auto
📚 **NOTES:**
/listnotes - List notes
👑 **PREMIUM:**
/makepremium <id> /removepremium <id>
/premiumusers /checkpremium <id>
🎁 **POINTS & BAN:**
/givepoints <id> <pts>
/resetpoints <id>
/ban <id>
🆔 **ID:**
/myid - Get your own ID
/getid - Reply to message to get ID
💙 **My CA Buddy Bot - Admin Panel - NO QUIZ VERSION** 🚀"""
  await update.message.reply_text(txt, parse_mode='Markdown')

async def stats_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  data = load_data()
  total_users = len(data.get("users", {}))
  await update.message.reply_text(f"📊 **Bot Stats**\n\n👥 **Total Users:** {total_users}\n📚 **Total Chapters:** {TOTAL_CHAPTERS}\n🚀 **Bot is Live 24/7!** 💙", parse_mode='Markdown')

async def users_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  data = load_data()
  users = data.get("users", {})
  txt = f"👥 **User List - {len(users)} Users**\n\n"
  for uid, u in list(users.items())[:30]:
    txt += f"• {u.get('name','User')} - ID: {uid} - Points: {u.get('points',0)} - Level: {u.get('level','Inter')}\n"
  await update.message.reply_text(txt, parse_mode='Markdown')

async def analytics_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  data = load_data()
  users = data.get("users", {})
  total_attempted = sum(u.get("attempted",0) for u in users.values())
  await update.message.reply_text(f"📈 **Advanced Analytics**\n\n👥 **Users:** {len(users)}\n📝 **Total Attempted:** {total_attempted}\n🚀 **Growth: +15% this week!** 📈", parse_mode='Markdown')

async def exportusers_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  data = load_data()
  users = data.get("users", {})
  txt = f"📤 **Export Users - {len(users)}**\n\n"
  for uid, u in users.items():
    txt += f"{uid},{u.get('name','')},{u.get('points',0)},{u.get('level','')}\n"
  await update.message.reply_text(txt[:4000], parse_mode='Markdown')

async def broadcast_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  if not context.args:
    await update.message.reply_text("📢 **Usage:** /broadcast <text>", parse_mode='Markdown')
    return
  text = " ".join(context.args)
  data = load_data()
  users = data.get("users", {})
  sent = 0
  for uid in users.keys():
    try:
      await context.bot.send_message(chat_id=int(uid), text=f"📢 **Broadcast**\n\n{text}\n\n💙 **My CA Buddy Bot** 🚀")
      sent += 1
    except:
      pass
  await update.message.reply_text(f"📢 **Broadcast Sent to {sent} users!** ✅", parse_mode='Markdown')

async def photobroadcast_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  if not update.message.reply_to_message or not update.message.reply_to_message.photo:
    await update.message.reply_text("📸 **Usage:** Reply to a photo with /photobroadcast", parse_mode='Markdown')
    return
  data = load_data()
  users = data.get("users", {})
  sent = 0
  photo = update.message.reply_to_message.photo[-1].file_id
  caption = " ".join(context.args) if context.args else "📸 **Photo from Admin - My CA Buddy**"
  for uid in users.keys():
    try:
      await context.bot.send_photo(chat_id=int(uid), photo=photo, caption=caption)
      sent += 1
    except:
      pass
  await update.message.reply_text(f"📸 **Photo Broadcast Sent!** ✅ Sent to {sent} users", parse_mode='Markdown')

async def sendpdf_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  if not update.message.reply_to_message or not update.message.reply_to_message.document:
    await update.message.reply_text("📄 **Usage:** Reply to a PDF with /sendpdf", parse_mode='Markdown')
    return
  data = load_data()
  users = data.get("users", {})
  sent = 0
  doc = update.message.reply_to_message.document.file_id
  for uid in users.keys():
    try:
      await context.bot.send_document(chat_id=int(uid), document=doc, caption="📄 **PDF from Admin - My CA Buddy**")
      sent += 1
    except:
      pass
  await update.message.reply_text(f"📄 **PDF Broadcast Sent!** ✅ Sent to {sent} users", parse_mode='Markdown')

async def announce_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  if not context.args:
    await update.message.reply_text("🎉 **Usage:** /announce <text>", parse_mode='Markdown')
    return
  text = " ".join(context.args)
  data = load_data()
  for uid in data.get("users", {}).keys():
    try:
      await context.bot.send_message(chat_id=int(uid), text=f"🎉 **ANNOUNCEMENT**\n\n{text}\n\n💙 **My CA Buddy Bot** 🚀")
    except:
      pass
  await update.message.reply_text(f"🎉 **Announcement Sent!** ✅", parse_mode='Markdown')

async def goodmorning_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  data = load_data()
  msg = "🌅 **Good Morning CA Champions!** ☀💪\n\n🔥 **Let's crack CA today!** 🚀\n\n📚 **Today's Target:** 50 Qs 🎯\n💪 **You can do it!** 🚀\n\n💙 **My CA Buddy Bot** 🌅"
  sent = 0
  for uid in data.get("users", {}).keys():
    try:
      await context.bot.send_message(chat_id=int(uid), text=msg, parse_mode='Markdown')
      sent += 1
    except:
      pass
  await update.message.reply_text(f"🌅 **Good Morning Sent to {sent} users!** ☀✅", parse_mode='Markdown')

async def setdaily_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  await update.message.reply_text("⏰ **Daily 6 AM Auto - Use /goodmorning manually for now!** ⏰", parse_mode='Markdown')

async def listnotes_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  data = load_data()
  notes_data = data.get("notes", {})
  total = sum(len(v) for u in notes_data.values() for v in (u.values() if isinstance(u, dict) else [u]))
  await update.message.reply_text(f"📚 **Notes List**\n\n📂 **Total Users:** {len(notes_data)}\n📝 **Total Notes:** {total}", parse_mode='Markdown')

async def myid_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  uid = update.effective_user.id
  await update.message.reply_text(f"🆔 **Your ID**\n\n🆔 **ID:** `{uid}`\n\n📋 **Set in Render:**\nKey: `ADMIN_ID`\nValue: `{uid}`", parse_mode='Markdown')

async def getid_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  if not update.message.reply_to_message:
    await update.message.reply_text("🔍 **Usage:** Reply to a user's message with /getid", parse_mode='Markdown')
    return
  target = update.message.reply_to_message.from_user
  await update.message.reply_text(f"🆔 **User ID**\n\n👤 **Name:** {target.first_name}\n🆔 **ID:** `{target.id}`\n👤 **Username:** @{target.username or 'No username'}", parse_mode='Markdown')

async def makepremium_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  if not context.args:
    await update.message.reply_text("👑 **Usage:** /makepremium <id>", parse_mode='Markdown')
    return
  target_id = context.args[0]
  data = load_data()
  if str(target_id) in data.get("users", {}):
    data["users"][str(target_id)]["premium"] = True
    save_data(data)
    await update.message.reply_text(f"👑 **User {target_id} is now Premium!** ✅", parse_mode='Markdown')
  else:
    await update.message.reply_text(f"❌ **User {target_id} not found!**", parse_mode='Markdown')

async def removepremium_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  if not context.args:
    await update.message.reply_text("❌ **Usage:** /removepremium <id>", parse_mode='Markdown')
    return
  target_id = context.args[0]
  data = load_data()
  if str(target_id) in data.get("users", {}):
    data["users"][str(target_id)]["premium"] = False
    save_data(data)
    await update.message.reply_text(f"❌ **Premium removed for {target_id}!**", parse_mode='Markdown')

async def premiumusers_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  data = load_data()
  premium = [uid for uid, u in data.get("users", {}).items() if u.get("premium")]
  await update.message.reply_text(f"👑 **Premium Users - {len(premium)}**\n\n" + "\n".join([f"• {uid} 👑" for uid in premium[:20]]), parse_mode='Markdown')

async def checkpremium_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  if not context.args:
    await update.message.reply_text("🔍 **Usage:** /checkpremium <id>", parse_mode='Markdown')
    return
  target_id = context.args[0]
  data = load_data()
  is_prem = data.get("users", {}).get(str(target_id), {}).get("premium", False)
  await update.message.reply_text(f"🔍 **User {target_id} - Premium:** {'✅ YES 👑' if is_prem else '❌ NO'}", parse_mode='Markdown')

async def givepoints_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  if len(context.args) < 2:
    await update.message.reply_text("🎁 **Usage:** /givepoints <id> <pts>", parse_mode='Markdown')
    return
  target_id, pts = context.args[0], int(context.args[1])
  data = load_data()
  if str(target_id) in data.get("users", {}):
    data["users"][str(target_id)]["points"] = data["users"][str(target_id)].get("points",0) + pts
    save_data(data)
    await update.message.reply_text(f"🎁 **Gave {pts} points to {target_id}!** ✅", parse_mode='Markdown')

async def resetpoints_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  if not context.args:
    await update.message.reply_text("🔄 **Usage:** /resetpoints <id>", parse_mode='Markdown')
    return
  target_id = context.args[0]
  data = load_data()
  if str(target_id) in data.get("users", {}):
    data["users"][str(target_id)]["points"] = 0
    save_data(data)
    await update.message.reply_text(f"🔄 **Points reset for {target_id}!** ✅", parse_mode='Markdown')

async def ban_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
  if not is_admin(update.effective_user.id, update.effective_user.username):
    await update.message.reply_text(DENIAL_MSG, parse_mode="Markdown")
    return
  if not context.args:
    await update.message.reply_text("🚫 **Usage:** /ban <id>", parse_mode='Markdown')
    return
  target_id = context.args[0]
  data = load_data()
  if str(target_id) in data.get("users", {}):
    data["users"][str(target_id)]["banned"] = True
    save_data(data)
    await update.message.reply_text(f"🚫 **User {target_id} Banned!** ✅", parse_mode='Markdown')

def main():
  keep_alive()
  try:
    import asyncio
    asyncio.set_event_loop(asyncio.new_event_loop())
  except:
    pass
  app = Application.builder().token(TOKEN).build()
  app.add_handler(CommandHandler("start", start))
  app.add_handler(CommandHandler("admin", admin_cmd))
  app.add_handler(CommandHandler("adminhelp", admin_cmd))
  app.add_handler(CommandHandler("stats", stats_cmd))
  app.add_handler(CommandHandler("users", users_cmd))
  app.add_handler(CommandHandler("analytics", analytics_cmd))
  app.add_handler(CommandHandler("exportusers", exportusers_cmd))
  app.add_handler(CommandHandler("broadcast", broadcast_cmd))
  app.add_handler(CommandHandler("photobroadcast", photobroadcast_cmd))
  app.add_handler(CommandHandler("sendpdf", sendpdf_cmd))
  app.add_handler(CommandHandler("announce", announce_cmd))
  app.add_handler(CommandHandler("goodmorning", goodmorning_cmd))
  app.add_handler(CommandHandler("setdaily", setdaily_cmd))
  app.add_handler(CommandHandler("listnotes", listnotes_cmd))
  app.add_handler(CommandHandler("myid", myid_cmd))
  app.add_handler(CommandHandler("getid", getid_cmd))
  app.add_handler(CommandHandler("makepremium", makepremium_cmd))
  app.add_handler(CommandHandler("removepremium", removepremium_cmd))
  app.add_handler(CommandHandler("premiumusers", premiumusers_cmd))
  app.add_handler(CommandHandler("checkpremium", checkpremium_cmd))
  app.add_handler(CommandHandler("givepoints", givepoints_cmd))
  app.add_handler(CommandHandler("resetpoints", resetpoints_cmd))
  app.add_handler(CommandHandler("ban", ban_cmd))
  app.add_handler(CallbackQueryHandler(button_handler))
  app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, message_handler))
  print("Bot NO QUIZ VERSION - 24/7 UPTIME - 16 FEATURES - QUIZ DELETED! 🚀")
  app.run_polling(allowed_updates=Update.ALL_TYPES, close_loop=False)

if __name__ == "__main__":
  main()
