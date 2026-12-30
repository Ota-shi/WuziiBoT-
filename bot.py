import sys, types
try:
 import imghdr
except:
 m = types.ModuleType("imghdr")
 m.what = lambda f, h=None: None
 sys.modules["imghdr"] = m

import os, json, time, threading, random, string
from datetime import datetime, timedelta
from telegram import *
from telegram.ext import *

T = os.getenv("TOKEN")
A = 7088023034
O = "@ownersween"
G = "https://t.me/+9pacVks3-1djZWE1"
NOTIFY_GROUP = -1002862291851
PAY_GROUP = -1002968235657

def IST():
 return (datetime.utcnow() + timedelta(hours=5, minutes=30)).strftime("%d %b %Y, %I:%M %p IST")
def F(s):
 o = ""
 for ch in str(s):
  if 'A' <= ch <= 'Z': o += chr(0x1D5A0 + ord(ch) - 65)
  elif 'a' <= ch <= 'z': o += chr(0x1D5BA + ord(ch) - 97)
  elif '0' <= ch <= '9': o += chr(0x1D7CE + ord(ch) - 48)
  else: o += ch
 return o

AUTO = {"hi": "Hlw Beb.!","bye": "Bye Beb I promise I miss You.!","good morning": "Good Morning Beb 🌷.","good night": "Good Night Beb 🌷.",}

# START WELCOME me Commands - Owner wale nahi hai
START_CMDS = """\n\nUser Commands:
 /start - Start Bot
 /profile - My Profile
 /rank - Top 10 Rank
 /bal - My Balance
 /daily - Daily Free Gems
 /spin - Spin And Win
 /ship - Check Couple Match
 /superchat 10 Hello - Pin 2 Min
 /rose 5 - Send Rose
 /crystal 5 - Send Crystal
 /gems 5 - Send Gems
 /secret Hi - Secret Msg
 /bonus - My Bonus
 /addbal - Add Coins
 /upi 9876@paytm - Save UPI
 /withdraw 150 - Withdraw Min 100
 /tops - Top 10
 /couple - Make Couple
 /cmsg Hi - Couple Msg
 /breakup - Breakup
 /dream Hi - Dream Msg At 12 AM
 /rules - Group Rules
 /active - Top Active Members
 /status - Group Active Or Dead

Group Manage Commands (Admin Only):
 /pin - Pin Msg
 /del - Delete Msg
 /promote - Promote User
 /demote - Demote User
 /lock - Lock Group
 /unlock - Unlock Group
 /setpin 123456 - Set Pin Lock
 /depin - Remove Pin Lock
 /warn - Warn User
 /mute - Mute User
 /unmute - Unmute User
 /kick - Kick User
 /purge 20 - Delete Msgs
 /id - Get ID
 /info - User Info
 /admins - Admin List
 /setwelcome Hi {name} - Set Welcome
 /setgoodbye Bye {name} - Set Goodbye
 /welcome on / off - Welcome On Off
 @all - Mention All
 /antilink on / off - Link Delete
 /spy on / off - Spy Mode
 /setrules - Set Rules
 /filter <word> - Ban Word
 /filters - Filter List
 /delfilter <word> - Remove Filter
 /BioOn - Bio Link Check On
 /BioOff - Bio Link Check Off"""

try: DB = json.load(open("db.json"))
except: DB = {"u":{},"g":{},"s":{"w":None,"t":None,"b":None,"cap":None,"qr":None,"upi":None},"se":{},"wr":{},"be":0,"st":0,"tmp":{},"pay":{},"groups":[],"msgcount":{},"pinlock":{},"unlocked":{},"warns":{},"wel":{},"bye":{},"wel_on":{},"gusers":{},"antilink":{},"couples":{},"dreams":[],"spy":{},"spylog":{},"rules":{},"filters":{},"gactive":{},"gmsg":{},"bio_on":{},"bio_warn":{}}
for k,v in [("tmp",{}),("pay",{}),("groups",[]),("g",{}),("msgcount",{}),("pinlock",{}),("unlocked",{}),("warns",{}),("wel",{}),("bye",{}),("wel_on",{}),("gusers",{}),("antilink",{}),("couples",{}),("dreams",[]),("spy",{}),("spylog",{}),("rules",{}),("filters",{}),("gactive",{}),("gmsg",{}),("bio_on",{}),("bio_warn",{})]:
 if k not in DB: DB[k] = v
def sv(): json.dump(DB, open("db.json","w"))
def gu(i):
 i = str(i)
 return DB["u"].setdefault(i, {"n":"","c":0,"sp":0,"r":0,"cr":0,"ge":0,"b":0,"bl":0,"bu":0,"ce":0,"sr":0,"upi":"","ld":0,"st":0,"sd":"","ban":0})
def cash(i):
 u = gu(i); return u["ce"] + u["b"]
def track(u):
 try:
  chat = u.effective_chat
  if chat.type in ["group","supergroup"]:
   if chat.id not in DB["groups"]: DB["groups"].append(chat.id); sv()
   gid = str(chat.id); uid = str(u.effective_user.id)
   DB["gusers"].setdefault(gid, {})[uid] = u.effective_user.first_name; sv()
  elif chat.type == "private": gu(u.effective_user.id)
 except: pass
def is_ban(uid): return gu(uid).get("ban",0) == 1
def is_admin(bot, chat_id, user_id):
 if user_id == A: return True
 try:
  m = bot.get_chat_member(chat_id, user_id)
  return m.status in ["administrator","creator"]
 except: return False
def is_owner(uid): return uid == A
def add_bot_earn(amt):
 DB["be"] += amt
 o = gu(A); o["ce"] += amt; o["n"] = "Owner"; sv()
def pay_msg(bot, txt):
 try: bot.send_message(PAY_GROUP, txt)
 except: pass
def lv(c):
 for l,(a,t) in enumerate([(100,"Newbie"),(300,"Rising Star"),(600,"Super Star"),(1000,"Queen / King"),(2000,"Legend")]):
  if c < a: return l, a-c, t
 return 5, 0, "Sweet Spy Legend"
def rk(i):
 s = sorted(DB["u"].items(), key=lambda x: x[1]["ce"]+x[1]["b"], reverse=True)
 return next((j+1 for j,(k,_) in enumerate(s) if k==str(i)), len(s)+1)
def kb():
  return InlineKeyboardMarkup([[InlineKeyboardButton(F("Kidnap Karlo"), callback_data="k")],[InlineKeyboardButton("Owner", url="https://t.me/ownersween"), InlineKeyboardButton("Group", url="https://t.me/+9pacVks3-1djZWE1")],[InlineKeyboardButton(F("Command"), callback_data="cmd")]])
def cmds():
 return F("Commands List\n") + F(START_CMDS)
def group_owner_kb(bot, chat_id):
 # Us group ke Owner ka button - Click karte hi owner profile khulega
 try:
  ad = bot.get_chat_administrators(chat_id)
  for a in ad:
   if a.status == "creator":
    u = a.user
    if u.username: url = f"https://t.me/{u.username}"
    else: url = f"tg://user?id={u.id}"
    return InlineKeyboardMarkup([[InlineKeyboardButton(F("Owner"), url=url), InlineKeyboardButton("Group", url=G)]])
 except: pass
 return InlineKeyboardMarkup([[InlineKeyboardButton("Owner", url=f"https://t.me/{O[1:]}"), InlineKeyboardButton("Group", url=G)]])

def notify_start(bot, user):
 if user.id == A: return
 uname = f"@{user.username}" if user.username else "No Username"
 txt = F(f"New User Started Bot!\n\nName: {user.first_name}\nUsername: {uname}\nUser ID: {user.id}\nTime: {IST()}")
 try:
  ph = bot.get_user_profile_photos(user.id, limit=1)
  if ph.total_count: bot.send_photo(A, ph.photos[0][-1].file_id, caption=txt); return
 except: pass
 try: bot.send_message(A, txt)
 except: pass
def get_link(bot, chat_id):
 try: return bot.export_chat_invite_link(chat_id)
 except:
  try:
   ch = bot.get_chat(chat_id)
   return f"@{ch.username}" if ch.username else "No Link - Private Group"
  except: return "No Link"
def notify_group_event(bot, chat, adder, action):
 link = get_link(bot, chat.id)
 aname = adder.first_name if adder else "Unknown"
 auname = f"@{adder.username}" if adder and adder.username else "No Username"
 aid = adder.id if adder else "Unknown"
 txt = F(f"Bot {action} In Group!\n\nGroup Name: {chat.title}\nGroup ID: {chat.id}\nGroup Link: {link}\n\nBy Name: {aname}\nBy Username: {auname}\nBy User ID: {aid}\nTime: {IST()}")
 try: bot.send_message(A, txt)
 except: pass
 try: bot.send_message(NOTIFY_GROUP, txt)
 except: pass
 if action == "Added":
  try: bot.send_message(chat.id, F(f"Hello {chat.title}!\nThanks {aname} For Adding Me!\nTap /start For Fun!"))
  except: pass

def start(u,c):
 track(u)
 if is_ban(u.effective_user.id): return u.message.reply_text("You Are Banned.")
 v = gu(u.effective_user.id); v["n"] = u.effective_user.first_name; sv()
 notify_start(c.bot, u.effective_user)
 if c.args and c.args[0] == "kidnap":
  u.message.reply_text(F(f"Hey {u.effective_user.first_name}!\nYou Got Kidnapped By Sweet Spy!\nWelcome To WuZii!\nTap /start For Fun!")); return
 if c.args and c.args[0] == "addbal": return addbal(u,c)
 cap = DB["s"].get("cap")
 if cap: t = cap.replace("{name}", u.effective_user.first_name)
 else:
  t = F(f"Hello {u.effective_user.first_name}... Welcome To WuZii\n\nI'm Your Cute Bot\nTap /start For Fun\n\n/superchat /rose /crystal\n/gems /secret /ship\nKaro And Make Friends\n\n/superchat 10 Hello - Pin 2 Min\n/rose 5 | /crystal 5 | /gems 5\n/secret Hi")
  t = "🌸 " + t + " ♡"
 # FIX: START Welcome me Commands add kiya
 t = t + F(START_CMDS)
 p = DB["s"].get("w")
 return c.bot.send_photo(u.effective_chat.id, p, caption=t, reply_markup=kb()) if p else u.message.reply_text(t, reply_markup=kb())

def bioon_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 DB["bio_on"][str(u.effective_chat.id)] = True; sv()
 u.message.reply_text(F("Bio Check On!\nAb Kisi Ki Bio Me Link Hoga To Msg Delete Ho Jayega!"))
def biooff_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 DB["bio_on"][str(u.effective_chat.id)] = False; sv()
 u.message.reply_text(F("Bio Check Off!"))
def filter_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not c.args: return u.message.reply_text(F("Usage:\n/filter <word> - Add Word\n/filters - List\n/delfilter <word> - Remove"))
 gid = str(u.effective_chat.id); w = " ".join(c.args).lower().strip()
 DB["filters"].setdefault(gid, [])
 if w not in DB["filters"][gid]: DB["filters"][gid].append(w); sv()
 u.message.reply_text(F(f"Filter Added!\nWord: {w}\nKoi Ye Word Likhega To Msg Delete Ho Jayega!"))
def filters_cmd(u,c):
 gid = str(u.effective_chat.id); lst = DB["filters"].get(gid, [])
 if not lst: return u.message.reply_text(F("No Filter Words!"))
 u.message.reply_text(F(f"Filter Words:\n") + "\n".join([f"- {x}" for x in lst]))
def delfilter_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not c.args: return u.message.reply_text(F("Usage: /delfilter <word>"))
 gid = str(u.effective_chat.id); w = " ".join(c.args).lower().strip()
 lst = DB["filters"].get(gid, [])
 if w in lst: lst.remove(w); sv(); u.message.reply_text(F(f"Filter Removed! Word: {w}"))
 else: u.message.reply_text(F("Word Not Found In Filter!"))
def active_cmd(u,c):
 gid = str(u.effective_chat.id); mp = DB["gmsg"].get(gid, {})
 if not mp: return u.message.reply_text(F("No Activity Yet!"))
 s = sorted(mp.items(), key=lambda x: x[1].get("c",0), reverse=True)[:10]
 m = ["🥇","🥈","🥉","4️⃣","5️⃣","6️⃣","7️⃣","8️⃣","9️⃣","🔟"]; x = F("Top 10 Active Members\n")
 for j,(k,d) in enumerate(s): x += f"{m[j]} {d.get('n','User')} - {d.get('c',0)} Msgs\n"
 u.message.reply_text(x)
def status_cmd(u,c):
 gid = str(u.effective_chat.id)
 act = DB["gactive"].get(gid, {"c":0,"last":0,"today":0})
 now = int(time.time()); last = act.get("last",0); diff = now - last
 total = DB["msgcount"].get(gid, 0)
 if last == 0:
  u.message.reply_text(F(f"Group Status: Dead!\nNo Messages Yet!\nTotal Msgs: {total}")); return
 if diff < 300:
  st = "Very Active! 🔥"; msg = "Group Ekdum Active Hai! Sab Chat Kar Rahe Hai!"
 elif diff < 3600:
  st = "Active! 🌷"; msg = "Group Active Hai! Thoda Slow Hai But Alive Hai!"
 elif diff < 86400:
  st = "Slow! 🥲"; msg = "Group Slow Ho Gaya Hai! Koi Baat Nahi Kar Raha!"
 else:
  st = "Dead! 💀"; msg = "Group Dead Ho Gaya Hai! @all Karke Sabko Bulao!"
 u.message.reply_text(F(f"Group Status: {st}\n{msg}\nTotal Msgs: {total}\nLast Msg: {int(diff//60)} Min Ago"))
def setrules_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not c.args: return u.message.reply_text(F("Usage: /setrules 1. No Abuse 2. No Link 3. Respect All"))
 DB["rules"][str(u.effective_chat.id)] = " ".join(c.args); sv()
 u.message.reply_text(F("Rules Saved!"))
def rules_cmd(u,c):
 gid = str(u.effective_chat.id)
 r = DB["rules"].get(gid)
 if not r: r = "1. No Abuse\n2. No Link\n3. Respect Everyone\n4. No Spam\n5. Enjoy And Make Friends!"
 u.message.reply_text(F(f"Group Rules\n\n{r}"))
def antilink_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not c.args: return u.message.reply_text(F("Usage: /antilink on OR /antilink off"))
 on = c.args[0].lower() == "on"
 DB["antilink"][str(u.effective_chat.id)] = on; sv()
 u.message.reply_text(F(f"Antilink {'On! Links Will Be Deleted!' if on else 'Off!'}"))
def spy_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not c.args: return u.message.reply_text(F("Usage: /spy on OR /spy off"))
 gid = str(u.effective_chat.id)
 if c.args[0].lower() == "on":
  DB["spy"][gid] = int(time.time()) + 60; DB["spylog"][gid] = []; sv()
  u.message.reply_text(F("Spy Mode On! For 1 Min I Will Watch All Messages And Send Report To Admin!"))
  def stop_spy():
   time.sleep(62)
   logs = DB["spylog"].get(gid, [])
   DB["spy"][gid] = 0; sv()
   txt = F(f"Spy Report For {u.effective_chat.title}\nTime: {IST()}\n\n")
   if not logs: txt += F("No Messages!")
   else:
    for l in logs[:30]: txt += f"{l}\n"
   try: c.bot.send_message(A, txt)
   except: pass
   try: c.bot.send_message(u.effective_chat.id, F("Spy Mode Off! Report Sent To Admin!"))
   except: pass
  threading.Thread(target=stop_spy, daemon=True).start()
 else:
  DB["spy"][gid] = 0; sv(); u.message.reply_text(F("Spy Mode Off!"))
def couple_cmd(u,c):
 track(u)
 if not u.message.reply_to_message: return u.message.reply_text(F("Reply To Someone + /couple"))
 tg = u.message.reply_to_message.from_user
 me = u.effective_user
 if tg.id == me.id: return u.message.reply_text(F("Cannot Couple With Yourself!"))
 gid = str(u.effective_chat.id)
 DB["couples"].setdefault(gid, {})
 DB["couples"][gid][str(me.id)] = str(tg.id); DB["couples"][gid][str(tg.id)] = str(me.id); sv()
 u.message.reply_text(F(f"Couple Made!\n{me.first_name} x {tg.first_name} Are Now Couple!\nUse /cmsg To Chat Secretly!\nUse /breakup To Breakup!"))
def cmsg_cmd(u,c):
 if not c.args: return u.message.reply_text(F("Usage: /cmsg Hi Love"))
 partner = None
 for g, mp in DB["couples"].items():
  if str(u.effective_user.id) in mp: partner = mp[str(u.effective_user.id)]; break
 if not partner: return u.message.reply_text(F("You Have No Couple! First Make Couple With /couple"))
 try: c.bot.send_message(int(partner), F(f"Couple Msg From {u.effective_user.first_name}\n\n{' '.join(c.args)}\n\nReply With /cmsg"))
 except: return u.message.reply_text(F("Your Couple Has Blocked Bot!"))
 u.message.reply_text(F("Couple Msg Sent!"))
def breakup_cmd(u,c):
 for g, mp in list(DB["couples"].items()):
  if str(u.effective_user.id) in mp:
   partner = mp.pop(str(u.effective_user.id))
   if partner in mp: del mp[partner]
   sv(); u.message.reply_text(F("Breakup Done! You Are Single Now!")); return
 u.message.reply_text(F("You Have No Couple!"))
def dream_cmd(u,c):
 if not u.message.reply_to_message or not c.args: return u.message.reply_text(F("Reply To Someone + /dream I Like You"))
 tg = u.message.reply_to_message.from_user
 DB["dreams"].append({"to": tg.id, "to_name": tg.first_name, "from": u.effective_user.first_name, "msg": " ".join(c.args), "sent": 0}); sv()
 u.message.reply_text(F(f"Dream Msg Saved!\nAt 12 AM I Will Send Your Msg To {tg.first_name} In DM!\nMsg: {' '.join(c.args)}"))
def dream_checker(bot):
 while True:
  try:
   now = datetime.utcnow() + timedelta(hours=5, minutes=30)
   if now.hour == 0 and now.minute == 0:
    for d in DB["dreams"]:
     if d.get("sent") == 0:
      try: bot.send_message(d["to"], F(f"Dream Msg For You!\n\nFrom: {d['from']}\nMsg: {d['msg']}\n\nSweet Dreams!"))
      except: pass
      d["sent"] = 1
    sv(); time.sleep(70)
  except: pass
  time.sleep(30)
def warn_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not u.message.reply_to_message: return u.message.reply_text(F("Reply To User + /warn"))
 tg = u.message.reply_to_message.from_user; gid = str(u.effective_chat.id)
 DB["warns"].setdefault(gid, {}); DB["warns"][gid][str(tg.id)] = DB["warns"][gid].get(str(tg.id), 0) + 1; w = DB["warns"][gid][str(tg.id)]; sv()
 if w >= 3:
  try: c.bot.restrict_chat_member(u.effective_chat.id, tg.id, ChatPermissions(can_send_messages=False), until_date=int(time.time())+3600)
  except: pass
  DB["warns"][gid][str(tg.id)] = 0; sv(); u.message.reply_text(F(f"{tg.first_name} Got 3 Warns! Muted For 1 Hour!"))
 else: u.message.reply_text(F(f"{tg.first_name} Warned! Warn: {w}/3"))
def mute_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not u.message.reply_to_message: return u.message.reply_text(F("Reply To User + /mute"))
 tg = u.message.reply_to_message.from_user
 try: c.bot.restrict_chat_member(u.effective_chat.id, tg.id, ChatPermissions(can_send_messages=False)); u.message.reply_text(F(f"{tg.first_name} Muted!"))
 except: u.message.reply_text(F("I Need Restrict Permission!"))
def unmute_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not u.message.reply_to_message: return u.message.reply_text(F("Reply To User + /unmute"))
 tg = u.message.reply_to_message.from_user
 try: c.bot.restrict_chat_member(u.effective_chat.id, tg.id, ChatPermissions(can_send_messages=True, can_send_media_messages=True, can_send_polls=True, can_send_other_messages=True, can_add_web_page_previews=True)); u.message.reply_text(F(f"{tg.first_name} Unmuted!"))
 except: u.message.reply_text(F("I Need Restrict Permission!"))
def kick_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not u.message.reply_to_message: return u.message.reply_text(F("Reply To User + /kick"))
 tg = u.message.reply_to_message.from_user
 try: c.bot.kick_chat_member(u.effective_chat.id, tg.id); c.bot.unban_chat_member(u.effective_chat.id, tg.id); u.message.reply_text(F(f"{tg.first_name} Kicked From Group!"))
 except: u.message.reply_text(F("I Need Kick Permission!"))
def demote_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not u.message.reply_to_message: return u.message.reply_text(F("Reply To User + /demote"))
 tg = u.message.reply_to_message.from_user
 try: c.bot.promote_chat_member(u.effective_chat.id, tg.id, can_change_info=False, can_delete_messages=False, can_invite_users=False, can_restrict_members=False, can_pin_messages=False, can_promote_members=False); u.message.reply_text(F(f"{tg.first_name} Demoted!"))
 except: u.message.reply_text(F("I Need Promote Permission!"))
def purge_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 n = int(c.args[0]) if c.args and c.args[0].isdigit() else 10
 n = min(n, 100); mid = u.message.message_id; deleted = 0
 for i in range(mid, mid-n-1, -1):
  try: c.bot.delete_message(u.effective_chat.id, i); deleted += 1
  except: pass
 m = u.message.reply_text(F(f"Purged {deleted} Messages!"))
 threading.Thread(target=lambda:(time.sleep(3), c.bot.delete_message(u.effective_chat.id, m.message_id)), daemon=True).start()
def id_cmd(u,c):
 if u.message.reply_to_message:
  tg = u.message.reply_to_message.from_user
  u.message.reply_text(f"Name: {tg.first_name}\nUsername: @{tg.username if tg.username else 'No Username'}\nUser ID: {tg.id}\nGroup ID: {u.effective_chat.id}")
 else: u.message.reply_text(f"Your Name: {u.effective_user.first_name}\nYour ID: {u.effective_user.id}\nChat ID: {u.effective_chat.id}")
def info_cmd(u,c):
 tg = u.message.reply_to_message.from_user if u.message.reply_to_message else u.effective_user
 v = gu(tg.id); uname = f"@{tg.username}" if tg.username else "No Username"
 txt = F(f"User Info\n\nName: {tg.first_name}\nUsername: {uname}\nUser ID: {tg.id}\nCash: {cash(tg.id)} Rs\nCoins: {v['c']}\nRose: {v['r']} Gems: {v['ge']}")
 try:
  ph = c.bot.get_user_profile_photos(tg.id, limit=1)
  if ph.total_count: return c.bot.send_photo(u.effective_chat.id, ph.photos[0][-1].file_id, caption=txt)
 except: pass
 u.message.reply_text(txt)
def admins_cmd(u,c):
 try:
  ad = c.bot.get_chat_administrators(u.effective_chat.id); x = F("Group Admins\n")
  for a in ad: x += f"• {a.user.first_name} - {a.status}\n"
  u.message.reply_text(x)
 except: u.message.reply_text(F("Cannot Get Admins!"))
def setwelcome_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not c.args: return u.message.reply_text(F("Usage: /setwelcome Welcome {name}"))
 DB["wel"][str(u.effective_chat.id)] = " ".join(c.args); DB["wel_on"][str(u.effective_chat.id)] = True; sv(); u.message.reply_text(F("Welcome Message Saved!"))
def setgoodbye_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not c.args: return u.message.reply_text(F("Usage: /setgoodbye Bye {name}"))
 DB["bye"][str(u.effective_chat.id)] = " ".join(c.args); sv(); u.message.reply_text(F("Goodbye Message Saved!"))
def welcome_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not c.args: return u.message.reply_text(F("Usage: /welcome on OR /welcome off"))
 on = c.args[0].lower() == "on"; DB["wel_on"][str(u.effective_chat.id)] = on; sv(); u.message.reply_text(F(f"Welcome {'On!' if on else 'Off!'}"))
def pin_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not u.message.reply_to_message: return u.message.reply_text(F("Reply To A Message + /pin"))
 try: c.bot.pin_chat_message(u.effective_chat.id, u.message.reply_to_message.message_id); u.message.reply_text(F("Pinned!"))
 except: u.message.reply_text(F("I Need Pin Permission!"))
def del_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not u.message.reply_to_message: return u.message.reply_text(F("Reply To A Message + /del"))
 try: c.bot.delete_message(u.effective_chat.id, u.message.reply_to_message.message_id); c.bot.delete_message(u.effective_chat.id, u.message.message_id)
 except: u.message.reply_text(F("I Need Delete Permission!"))
def promote_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not u.message.reply_to_message: return u.message.reply_text(F("Reply To User + /promote"))
 tg = u.message.reply_to_message.from_user
 try: c.bot.promote_chat_member(u.effective_chat.id, tg.id, can_change_info=True, can_delete_messages=True, can_invite_users=True, can_restrict_members=True, can_pin_messages=True, can_promote_members=False); u.message.reply_text(F(f"{tg.first_name} Promoted To Admin!"))
 except: u.message.reply_text(F("I Need Promote Permission!"))
def lock_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 try: c.bot.set_chat_permissions(u.effective_chat.id, ChatPermissions(can_send_messages=False, can_send_media_messages=False, can_send_polls=False, can_send_other_messages=False, can_add_web_page_previews=False)); u.message.reply_text(F("Group Locked!"))
 except: u.message.reply_text(F("I Need Restrict Permission!"))
def unlock_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 try: c.bot.set_chat_permissions(u.effective_chat.id, ChatPermissions(can_send_messages=True, can_send_media_messages=True, can_send_polls=True, can_send_other_messages=True, can_add_web_page_previews=True)); u.message.reply_text(F("Group Unlocked!"))
 except: u.message.reply_text(F("I Need Restrict Permission!"))
def setpin_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 if not c.args or not c.args[0].isdigit() or len(c.args[0]) != 6: return u.message.reply_text(F("Usage: /setpin 123456 - 6 Digit Only!"))
 DB["pinlock"][str(u.effective_chat.id)] = c.args[0]; DB["unlocked"][str(u.effective_chat.id)] = []; sv(); u.message.reply_text(F(f"Pin Lock Set! Pin: {c.args[0]}"))
def depin_cmd(u,c):
 if not is_admin(c.bot, u.effective_chat.id, u.effective_user.id): return u.message.reply_text(F("Only Group Admin Can Use This!"))
 gid = str(u.effective_chat.id)
 if gid in DB["pinlock"]: del DB["pinlock"][gid]
 if gid in DB["unlocked"]: del DB["unlocked"][gid]
 sv(); u.message.reply_text(F("Pin Lock Removed!"))
def on_group_message(u,c):
 chat = u.effective_chat
 if chat.type not in ["group","supergroup"]: return
 gid = str(chat.id); uid = u.effective_user.id; track(u)
 txt_raw = u.message.text or ""
 low = txt_raw.lower().strip()
 DB["gmsg"].setdefault(gid, {})
 ent = DB["gmsg"][gid].setdefault(str(uid), {"n": u.effective_user.first_name, "c": 0})
 ent["n"] = u.effective_user.first_name; ent["c"] += 1
 DB["gactive"][gid] = {"c": DB["gactive"].get(gid, {}).get("c",0)+1, "last": int(time.time())}
 sv()
 if DB["bio_on"].get(gid, False) and not is_admin(c.bot, chat.id, uid):
  try:
   ch = c.bot.get_chat(uid)
   bio = (ch.bio or "").lower()
   if any(x in bio for x in ["http","t.me","telegram.me",".com","www.",".in","linktr.ee","instagram.com"]):
    try: c.bot.delete_message(chat.id, u.message.message_id)
    except: pass
    wid = "".join(random.choices(string.ascii_letters+string.digits, k=10))
    DB["bio_warn"][wid] = {"tid": uid, "name": u.effective_user.first_name}; sv()
    try: c.bot.send_message(chat.id, F(f"{u.effective_user.first_name}, You Have A Private Message"), reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(F("See Private Message"), callback_data=f"bio_{wid}")]]))
    except: pass
    return
  except: pass
 if not is_admin(c.bot, chat.id, uid):
  for w in DB["filters"].get(gid, []):
   if w in low:
    try: c.bot.delete_message(chat.id, u.message.message_id)
    except: pass
    try: c.bot.send_message(chat.id, F(f"{u.effective_user.first_name}, This Word Is Not Allowed!"))
    except: pass
    return
 if "@all" in low:
  if not is_admin(c.bot, chat.id, uid):
   try: c.bot.delete_message(chat.id, u.message.message_id)
   except: pass
   try: c.bot.send_message(chat.id, F("Only Admin Can Use @all!"))
   except: pass
   return
  users_map = DB["gusers"].get(gid, {})
  if not users_map: return u.message.reply_text(F("No Users Found!"))
  mentions = ""
  for uid2, name in list(users_map.items())[:50]: mentions += f"[{name}](tg://user?id={uid2}) "
  try: c.bot.send_message(chat.id, F("Attention Everyone!\n") + mentions, parse_mode="Markdown")
  except: c.bot.send_message(chat.id, "Attention Everyone!")
  return
 if low in AUTO:
  try: u.message.reply_text(F(AUTO[low]))
  except: pass
  return
 if DB["spy"].get(gid, 0) > time.time():
  DB["spylog"].setdefault(gid, []).append(f"{u.effective_user.first_name}: {txt_raw[:80]}"); sv()
 if DB["antilink"].get(gid, False) and not is_admin(c.bot, chat.id, uid):
  if "http" in low or "t.me" in low or "telegram.me" in low or ".com" in low or "www." in low:
   try: c.bot.delete_message(chat.id, u.message.message_id)
   except: pass
   try: c.bot.send_message(chat.id, F(f"{u.effective_user.first_name}, Links Not Allowed Here!"))
   except: pass
   return
 pin = DB["pinlock"].get(gid)
 if pin and not is_admin(c.bot, chat.id, uid):
  unlocked_list = DB["unlocked"].get(gid, [])
  if txt_raw.strip() == pin:
   if uid not in unlocked_list: unlocked_list.append(uid); DB["unlocked"][gid] = unlocked_list; sv()
   try: c.bot.delete_message(chat.id, u.message.message_id)
   except: pass
   try: c.bot.send_message(chat.id, F(f"{u.effective_user.first_name} Unlocked Chatting Power!"))
   except: pass
   return
  if uid not in unlocked_list:
   try: c.bot.delete_message(chat.id, u.message.message_id)
   except: pass
   try: c.bot.send_message(chat.id, F(f"Enter Pin Code To Unlock Chatting Power\n{u.effective_user.first_name}, Send Pin First!"))
   except: pass
   return
 cnt = DB["msgcount"].get(gid, 0) + 1; DB["msgcount"][gid] = cnt; sv()
 if cnt % 30 == 0:
  try:
   kb2 = InlineKeyboardMarkup([[InlineKeyboardButton(F("Kidnap Me"), url=f"https://t.me/{c.bot.username}?start=kidnap")]])
   c.bot.send_message(chat.id, F("Hlw Beb Kidnapped Me"), reply_markup=kb2)
  except: pass
def setcap(u,c):
 if not is_owner(u.effective_user.id): return u.message.reply_text("Only Bot Owner!")
 if not c.args: return u.message.reply_text("Usage: /setcap Hello {name} Welcome")
 DB["s"]["cap"] = " ".join(c.args); sv(); u.message.reply_text("Caption Saved!")
def setqr(u,c):
 if not is_owner(u.effective_user.id) or not u.message.reply_to_message or not u.message.reply_to_message.photo: return u.message.reply_text("Reply To QR Photo + /setqr")
 DB["s"]["qr"] = u.message.reply_to_message.photo[-1].file_id; sv(); u.message.reply_text("QR Saved!")
def setupi(u,c):
 if not is_owner(u.effective_user.id) or not c.args: return u.message.reply_text("Usage: /setupi 9876@paytm")
 DB["s"]["upi"] = c.args[0]; sv(); u.message.reply_text(f"UPI Saved: {c.args[0]}")
def profile(u,c):
 track(u)
 if is_ban(u.effective_user.id): return
 t = u.message.reply_to_message.from_user if u.message.reply_to_message else u.effective_user
 v = gu(t.id); v["n"] = t.first_name; sv(); ca = cash(t.id); l,r,ti = lv(ca); k = rk(t.id)
 x = F(f"{t.first_name} - Profile\nCash: {ca} Rs\nRose: {v['r']} Gems: {v['ge']} Crystal: {v['cr']} Bonus: {v['b']} Locked: {v['bl']} Coins: {v['c']}\nLevel: {l} - {ti}\nRank: #{k}\nNext: {r} Rs") if r else F(f"{t.first_name} - Profile\nCash: {ca} Rs\nRose: {v['r']} Gems: {v['ge']} Crystal: {v['cr']} Bonus: {v['b']} Locked: {v['bl']} Coins: {v['c']}\nLevel: {l} - {ti}\nRank: #{k}\nMax Level!")
 try:
  ph = c.bot.get_user_profile_photos(t.id, limit=1)
  if ph.total_count: return c.bot.send_photo(u.effective_chat.id, ph.photos[0][-1].file_id, caption=x)
 except: pass
 u.message.reply_text(x)
def bal(u,c):
 track(u)
 t = u.message.reply_to_message.from_user if u.message.reply_to_message else u.effective_user
 v = gu(t.id); v["n"] = t.first_name; sv()
 x = F(f"{t.first_name} - Balance\nCash: {cash(t.id)} Rs\nRose: {v['r']} Crystal: {v['cr']} Gems: {v['ge']} Bonus: {v['b']} Locked: {v['bl']} ({v['sr']}/10) Coins: {v['c']}\n/withdraw <amt> Min 100 Rs")
 p = DB["s"].get("b")
 return c.bot.send_photo(u.effective_chat.id, p, caption=x) if p else u.message.reply_text(x)
def rank(u,c):
 track(u)
 t = u.message.reply_to_message.from_user if u.message.reply_to_message else u.effective_user
 gu(t.id)["n"] = t.first_name; sv(); ca = cash(t.id); l,r,ti = lv(ca)
 s = sorted(DB["u"].items(), key=lambda x: x[1]["ce"]+x[1]["b"], reverse=True)[:10]
 m = ["🥇","🥈","🥉","4️⃣","5️⃣","6️⃣","7️⃣","8️⃣","9️⃣","🔟"]; x = F("Top 10 Rank\n")
 for j,(k,d) in enumerate(s): x += f"{m[j]} {d['n']} - {d['ce']+d['b']} Rs - Lv{lv(d['ce']+d['b'])[0]}\n"
 x += F(f"\n{t.first_name} Rank #{rk(t.id)} | Lv{l} - {ti} | Cash: {ca} Rs | Next: {r} Rs")
 u.message.reply_text(x)
def daily(u,c):
 track(u)
 v = gu(u.effective_user.id); v["n"] = u.effective_user.first_name; n = time.time()
 if n - v["ld"] < 86400: return u.message.reply_text(F(f"Already Taken! Come After {int((86400-(n-v['ld']))//3600)}h"))
 v["ld"] = n; v["ge"] += 2; v["ce"] += 2; sv()
 u.message.reply_text(F(f"Daily Reward!\n+2 Gems! Total: {v['ge']}\nCome Tomorrow!"))
def spin(u,c):
 track(u)
 v = gu(u.effective_user.id); v["n"] = u.effective_user.first_name; t = time.strftime("%Y-%m-%d")
 if v["sd"] != t: v["st"] = 0; v["sd"] = t
 if v["st"] >= 3: return u.message.reply_text(F("Today 3 Spin Finished!"))
 v["st"] += 1
 p = random.choice([("1 Rose","r",1,2),("2 Gems","ge",2,2),("1 Crystal","cr",1,1),("5 Coins","c",5,0),("Nothing","x",0,0),("2 Rose","r",2,4)])
 if p[1] != "x": v[p[1]] += p[2]
 if p[1] in ("r","ge","cr"): v["ce"] += p[3]
 sv(); u.message.reply_text(F(f"Spin!\nYou Got: {p[0]}! Left: {3-v['st']}/3"))
def ship(u,c):
 track(u)
 if not u.message.reply_to_message and not c.args: return u.message.reply_text(F("Reply And Type /ship"))
 n2 = u.message.reply_to_message.from_user.first_name if u.message.reply_to_message else c.args[0]
 n1 = u.effective_user.first_name; pc = 50 + (hash(n1+n2) % 50)
 m = "Perfect Couple! Marry Now!" if pc > 90 else "Very Good Couple!" if pc > 70 else "You Can Try!" if pc > 50 else "Just Stay Friends!"
 u.message.reply_text(F(f"Ship!\n{n1} x {n2} = {pc}% Match!\n{m}"))
def addbal(u,c):
 track(u)
 if u.effective_chat.type != "private":
  return u.message.reply_text(F("This Command Works Only In PM"), reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("PM Me", url=f"https://t.me/{c.bot.username}?start=addbal")]]))
 v = gu(u.effective_user.id)
 kb2 = InlineKeyboardMarkup([[InlineKeyboardButton("Rs 100", callback_data="add_100"), InlineKeyboardButton("Rs 250", callback_data="add_250")],[InlineKeyboardButton("Rs 500", callback_data="add_500"), InlineKeyboardButton("Rs 1000", callback_data="add_1000")],[InlineKeyboardButton("Back", callback_data="home"), InlineKeyboardButton("Custom Amount", callback_data="add_custom")]])
 u.message.reply_text(F(f"Add Funds Via UPI\nBalance: {v['c']} Coins\n\nChoose Top-Up Amount Or Enter Custom Amount (Rs 10 - 50000):"), reply_markup=kb2)
def pay_text(oid, amt):
 UPI = DB["s"].get("upi") or "9876@paytm"
 return F(f"Pay Rs {amt} On {UPI}\nOrder ID: {oid}\nYou Will Get: {amt} Coins\n\nAfter Payment Send:\n/paydone {oid} <UTR>")
def addbal_cb(q, amt):
 oid = "WG_" + "".join(random.choices(string.ascii_uppercase+string.digits, k=8))
 DB.setdefault("pay", {})[oid] = {"uid": q.from_user.id, "amt": amt, "s": "wait"}; sv()
 txt = pay_text(oid, amt)
 pay_msg(q.bot, F(f"New Payment!\n{q.from_user.first_name}\nRs {amt}\nOrder: {oid}"))
 qr = DB["s"].get("qr")
 if qr:
  try: q.bot.send_photo(q.from_user.id, qr, caption=txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Check Status", callback_data=f"chk_{oid}")]])); return
  except: pass
 q.edit_message_text(txt, reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Check Status", callback_data=f"chk_{oid}")]]))
def on_text(u,c):
 if u.effective_chat.type != "private": return
 uid = str(u.effective_user.id)
 low = (u.message.text or "").lower().strip()
 if low in AUTO and DB.get("tmp", {}).get(uid) != "custom":
  u.message.reply_text(F(AUTO[low])); return
 if DB.get("tmp", {}).get(uid) == "custom":
  if not u.message.text.isdigit(): return u.message.reply_text(F("Send Only Number E.g. 100"))
  amt = int(u.message.text)
  if amt < 10 or amt > 50000: return u.message.reply_text(F("Amount 10 - 50000 Only!"))
  del DB["tmp"][uid]; sv()
  oid = "WG_" + "".join(random.choices(string.ascii_uppercase+string.digits, k=8))
  DB.setdefault("pay", {})[oid] = {"uid": u.effective_user.id, "amt": amt, "s": "wait"}; sv()
  txt = pay_text(oid, amt)
  qr = DB["s"].get("qr")
  if qr:
   try: return c.bot.send_photo(u.effective_chat.id, qr, caption=txt)
   except: pass
  return u.message.reply_text(txt)
def paydone(u,c):
 track(u)
 if len(c.args) < 2: return u.message.reply_text(F("/paydone <OrderID> <UTR> OR /paydone <UTR> <Amt>"))
 if c.args[0].startswith("WG_"):
  p = DB.get("pay", {}).get(c.args[0])
  if not p: return u.message.reply_text(F("Order Not Found!"))
  amt = p["amt"]; u.message.reply_text(F(f"Request Sent! Order: {c.args[0]} Amt: {amt} Rs Coins: {amt} Pending"))
  pay_msg(c.bot, F(f"Paydone!\n{u.effective_user.first_name}\nID: {u.effective_user.id}\nOrder: {c.args[0]} UTR: {c.args[1]}\nAmt: {amt} Rs Coins: {amt}\n/approve {u.effective_user.id} {amt}"))
  return
 try: a = int(c.args[1])
 except: return
 if a < 10: return u.message.reply_text(F("Minimum 10 Rs!"))
 co = a + (5 if a == 50 else 20 if a == 100 else 0)
 u.message.reply_text(F(f"Request Sent! Amt: {a} Rs Coins: {co} Pending"))
 pay_msg(c.bot, F(f"Coin Request!\n{u.effective_user.first_name}\nID: {u.effective_user.id}\nUTR: {c.args[0]}\nAmt: {a} Rs Coins: {co}\n/approve {u.effective_user.id} {co}"))
def approve(u,c):
 if not is_owner(u.effective_user.id) or len(c.args) < 2: return
 v = gu(c.args[0]); v["c"] += int(c.args[1]); sv(); u.message.reply_text(F(f"Approved! +{c.args[1]} Coins! Total: {v['c']}"))
 try: c.bot.send_message(int(c.args[0]), F(f"{c.args[1]} Coins Added! Total: {v['c']}"))
 except: pass
def addcoin(u,c):
 if not is_owner(u.effective_user.id) or len(c.args) < 2: return u.message.reply_text("Usage: /addcoin <id> <amt>")
 v = gu(c.args[0]); amt = int(c.args[1]); v["bl"] += amt; sv()
 u.message.reply_text(F(f"Done! +{amt} Rs Locked Bonus Added!\nUser Needs 10 Superchat To Unlock!"))
 try: c.bot.send_message(int(c.args[0]), F(f"You Got {amt} Rs Locked Bonus!\nDo 10 Superchat To Unlock!\nCheck /bonus"))
 except: pass
def superchat(u,c):
 track(u)
 if is_ban(u.effective_user.id): return
 if u.effective_chat.type == "private" or len(c.args) < 2: return u.message.reply_text(F("/superchat 10 Hello"))
 try: a = int(c.args[0])
 except: return
 if a < 10: return u.message.reply_text(F("Minimum 10 Rs!"))
 msg = " ".join(c.args[1:]); s = gu(u.effective_user.id); s["n"] = u.effective_user.first_name; ad = is_owner(u.effective_user.id)
 if not ad:
  if s["c"] < a: return u.message.reply_text(F(f"Coins Low! You Have: {s['c']}\nUse /addbal To Add Coins") + "\n/addbal")
  s["c"] -= a; s["sp"] += a
 tg = u.message.reply_to_message.from_user if u.message.reply_to_message else None
 if tg:
  us, ow, bo = a*5//10, a*2//10, a - a*5//10 - a*2//10
  t = gu(tg.id); t["n"] = tg.first_name; t["sr"] += 1
  if ad: t["bl"] += us
  else: t["ce"] += us
  if t["sr"] >= 10 and t["bl"]:
   t["b"] += t["bl"]; t["bu"] += t["bl"]; t["bl"] = 0; t["sr"] = 0
   try: c.bot.send_message(tg.id, F("Bonus Unlocked!\nYour Locked Bonus Is Now Unlocked!\nUse /bal To See"))
   except: pass
 else: us, ow, bo = 0, a*7//10, a - a*7//10
 DB["g"].setdefault(str(u.effective_chat.id), {"e":0})["e"] += ow
 add_bot_earn(bo)
 DB["st"] += 1; sv()
 if tg: txt = F(f"Super Chat\n{u.effective_user.first_name} Sent {a} Rs Superchat To {tg.first_name}\n\"{msg}\"\nUse /bal To See")
 else: txt = F(f"Super Chat\n{u.effective_user.first_name} Sent {a} Rs Superchat\n\"{msg}\"\nUse /bal To See")
 try:
  m = u.message.reply_text(txt)
  c.bot.pin_chat_message(u.effective_chat.id, m.message_id)
  def unpin():
   time.sleep(120)
   try: c.bot.unpin_chat_message(u.effective_chat.id, m.message_id)
   except: pass
  threading.Thread(target=unpin, daemon=True).start()
 except Exception as e: print("Pin Error:", e)
def gift(u,c,k):
 track(u)
 if is_ban(u.effective_user.id): return
 if not u.message.reply_to_message or not c.args or not c.args[0].isdigit(): return u.message.reply_text(F(f"Reply And Type /{k} 5"))
 n = int(c.args[0]); tg = u.message.reply_to_message.from_user; s = gu(u.effective_user.id)
 P = {"rose":(5,2,1,2),"crystal":(3,1,1,1),"gems":(2,1,0,1)}[k]
 pr, ue, oe, be = P
 if not is_owner(u.effective_user.id):
  if s["c"] < n*pr: return u.message.reply_text(F(f"Coins Low! You Have: {s['c']}\nUse /addbal To Add Coins") + "\n/addbal")
  s["c"] -= n*pr
 t = gu(tg.id); t["n"] = tg.first_name; t["ce"] += n*ue
 t[{"rose":"r","crystal":"cr","gems":"ge"}[k]] += n
 DB["g"].setdefault(str(u.effective_chat.id), {"e":0})["e"] += n*oe
 add_bot_earn(n*be)
 sv()
 u.message.reply_text(F(f"{u.effective_user.first_name} Gave {n} {k} To {tg.first_name}!"))
def secret(u,c):
 track(u)
 if u.effective_chat.type == "private" or not u.message.reply_to_message or not c.args: return u.message.reply_text(F("Reply And Type /secret I Like You"))
 tg = u.message.reply_to_message.from_user
 if tg.id == u.effective_user.id: return u.message.reply_text(F("Cannot Send To Yourself!"))
 sid = "".join(random.choices(string.ascii_letters+string.digits, k=10))
 DB["se"][sid] = {"f": u.effective_user.first_name, "t": tg.first_name, "tid": tg.id, "m": " ".join(c.args)}; sv()
 my_mid = u.message.message_id
 try: c.bot.delete_message(u.effective_chat.id, my_mid)
 except: pass
 u.message.reply_text(F(f"{tg.first_name}, Someone Sent A Secret Message"), reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(F("See Secret Message"), callback_data=f"s_{sid}")]]))
 try: c.bot.delete_message(u.effective_chat.id, my_mid)
 except: pass
def bonus(u,c):
 track(u)
 t = u.message.reply_to_message.from_user if u.message.reply_to_message else u.effective_user
 v = gu(t.id)
 u.message.reply_text(F(f"{t.first_name} - Bonus\nLocked: {v['bl']} Rs\nUnlocked: {v['bu']} Rs\n{v['sr']}/10 Superchat\nNeed {10-v['sr']} More To Unlock!"))
def upi(u,c):
 track(u)
 if not c.args: return u.message.reply_text(F("/upi 9876@paytm"))
 v = gu(u.effective_user.id); v["upi"] = c.args[0]; sv(); u.message.reply_text(F(f"UPI Saved: {c.args[0]}"))
def withdraw(u,c):
 track(u)
 v = gu(u.effective_user.id); ca = cash(u.effective_user.id)
 if not c.args or not c.args[0].isdigit(): return u.message.reply_text(F("/withdraw 150"))
 a = int(c.args[0])
 if a < 100: return u.message.reply_text(F("Minimum Withdraw 100 Rs!"))
 if a > ca: return u.message.reply_text(F(f"Low Balance! You Have: {ca} Rs"))
 if not v["upi"]: return u.message.reply_text(F("First Save /upi"))
 DB["wr"][str(u.effective_user.id)] = {"a": a, "n": u.effective_user.first_name, "u": v["upi"], "s": "p"}; sv()
 u.message.reply_text(F(f"Request Sent! {a} Rs - {v['upi']} Pending"))
 pay_msg(c.bot, F(f"Withdraw!\n{u.effective_user.first_name}\nID: {u.effective_user.id}\nAmt: {a} Rs UPI: {v['upi']}\n/approve_withdraw {u.effective_user.id} {a}"))
def approve_w(u,c):
 if not is_owner(u.effective_user.id) or len(c.args) < 2: return
 r = DB["wr"].get(c.args[0])
 if not r: return u.message.reply_text(F("No Request!"))
 v = gu(c.args[0]); a = int(c.args[1])
 left = a
 take_b = min(v["b"], left); v["b"] -= take_b; left -= take_b
 take_ce = min(v["ce"], left); v["ce"] -= take_ce; left -= take_ce
 r["s"] = "ok"; sv(); u.message.reply_text(F(f"Approved {a} Rs - {r['u']}"))
def tops(u,c):
 track(u)
 s = sorted(DB["u"].items(), key=lambda x: x[1]["ce"], reverse=True)[:10]
 m = ["🥇","🥈","🥉","4️⃣","5️⃣","6️⃣","7️⃣","8️⃣","9️⃣","🔟"]; x = F("Top 10\n")
 for j,(k,d) in enumerate(s): x += f"{m[j]} {d['n']} - {d['ce']} Rs\n"
 p = DB["s"].get("t")
 return c.bot.send_photo(u.effective_chat.id, p, caption=x) if p else u.message.reply_text(x)
def setpic(u,c,k):
 if not is_owner(u.effective_user.id) or not u.message.reply_to_message or not u.message.reply_to_message.photo: return u.message.reply_text(F("Reply To A Photo!"))
 DB["s"][k] = u.message.reply_to_message.photo[-1].file_id; sv(); u.message.reply_text(F("Saved!"))
def total(u,c):
 if not is_owner(u.effective_user.id): return
 u.message.reply_text(F(f"Total\nUsers: {len(DB['u'])}\nSuper: {DB['st']}\nBot Earn: {DB['be']} Rs\nOwner Balance: {cash(A)} Rs"))
def bcast(u,c):
 if not is_owner(u.effective_user.id): return u.message.reply_text("Only Bot Owner!")
 track(u)
 sent = 0; fail = 0
 if u.message.reply_to_message:
  r = u.message.reply_to_message
  for uid in list(DB["u"].keys()):
   try: c.bot.copy_message(int(uid), r.chat_id, r.message_id); sent += 1
   except: fail += 1
  for gid in list(DB["groups"]):
   try: c.bot.copy_message(int(gid), r.chat_id, r.message_id); sent += 1
   except: fail += 1
  return u.message.reply_text(f"Broadcast Done! Sent: {sent} | Failed: {fail}")
 if not c.args: return u.message.reply_text("Usage: Reply To Msg + /bcast OR /bcast <text>")
 msg = " ".join(c.args)
 for uid in list(DB["u"].keys()):
  try: c.bot.send_message(int(uid), f"📢 {msg}"); sent += 1
  except: fail += 1
 for gid in list(DB["groups"]):
  try: c.bot.send_message(int(gid), f"📢 {msg}"); sent += 1
  except: fail += 1
 u.message.reply_text(f"Broadcast Done! Sent: {sent} | Failed: {fail}")
def ban(u,c):
 if not is_owner(u.effective_user.id): return u.message.reply_text("Only Bot Owner!")
 if len(c.args) < 1: return u.message.reply_text("Usage: /ban <id>")
 v = gu(c.args[0]); v["ban"] = 1; sv(); u.message.reply_text(f"Banned! ID: {c.args[0]}")
def unban(u,c):
 if not is_owner(u.effective_user.id): return u.message.reply_text("Only Bot Owner!")
 if len(c.args) < 1: return u.message.reply_text("Usage: /unban <id>")
 v = gu(c.args[0]); v["ban"] = 0; sv(); u.message.reply_text(f"Unbanned! ID: {c.args[0]}")
def users(u,c):
 if not is_owner(u.effective_user.id): return u.message.reply_text("Only Bot Owner!")
 u.message.reply_text(f"Total Users: {len(DB['u'])} | Groups: {len(DB['groups'])}")
def give(u,c):
 if not is_owner(u.effective_user.id): return u.message.reply_text("Only Bot Owner!")
 if len(c.args) < 3: return u.message.reply_text("Usage: /give <id> rose 10")
 v = gu(c.args[0]); k = {"rose":"r","gems":"ge","crystal":"cr","coins":"c"}.get(c.args[1].lower())
 if not k: return u.message.reply_text("Use: rose / gems / crystal / coins")
 v[k] += int(c.args[2]); sv(); u.message.reply_text(f"Done! Gave {c.args[2]} {c.args[1]} to {c.args[0]}")
def on_new_members(u,c):
 bot_id = c.bot.id
 added = u.message.new_chat_members or []
 for m in added:
  if m.id == bot_id:
   track(u); notify_group_event(c.bot, u.effective_chat, u.message.from_user, "Added"); return
  gid = str(u.effective_chat.id)
  if DB["wel_on"].get(gid, True):
   txt = DB["wel"].get(gid, "Welcome {name} To Group! Make Friends And Enjoy!")
   txt = txt.replace("{name}", m.first_name).replace("{group}", u.effective_chat.title or "Group")
   r = DB["rules"].get(gid)
   if r: txt += f"\n\nRules:\n{r}"
   okb = group_owner_kb(c.bot, u.effective_chat.id)
   try:
    ph = c.bot.get_user_profile_photos(m.id, limit=1)
    if ph.total_count: c.bot.send_photo(u.effective_chat.id, ph.photos[0][-1].file_id, caption=F(txt), reply_markup=okb); continue
   except: pass
   try: c.bot.send_message(u.effective_chat.id, F(txt), reply_markup=okb)
   except: pass
def on_left_member(u,c):
 bot_id = c.bot.id
 left = u.message.left_chat_member
 if left and left.id == bot_id:
  if u.effective_chat.id in DB["groups"]: DB["groups"].remove(u.effective_chat.id); sv()
  notify_group_event(c.bot, u.effective_chat, u.message.from_user, "Kicked"); return
 gid = str(u.effective_chat.id)
 if left and left.id != bot_id:
  txt = DB["bye"].get(gid, "Bye {name} We Will Miss You!")
  txt = txt.replace("{name}", left.first_name)
  try: c.bot.send_message(u.effective_chat.id, F(txt))
  except: pass
def btn(u,c):
 q = u.callback_query; d = q.data
 try: q.answer()
 except: pass
 if d.startswith("bio_"):
  w = DB["bio_warn"].get(d[4:])
  if not w: return q.answer(F("Expired!"), show_alert=True)
  if q.from_user.id != w["tid"]: return q.answer(F("Only You Can See This!"), show_alert=True)
  return q.answer("Hi Beb Please Remove Your Bio Link 🍁💌", show_alert=True)
 if d.startswith("s_"):
  s = DB["se"].get(d[2:])
  if not s: return q.answer(F("Expired!"), show_alert=True)
  if q.from_user.id != s["tid"]: return q.answer(F(f"Only {s['t']} Can Read!"), show_alert=True)
  return q.answer(F(f"Secret From {s['f']}\n\n{s['m']}"), show_alert=True)
 if d.startswith("add_"):
  if d == "add_custom":
   DB["tmp"][str(q.from_user.id)] = "custom"; sv(); return q.edit_message_text(F("Enter Top-Up Amount (Rs)\nSend Amount Between 10 And 50000 (E.g. 100):"))
  if d == "add_cancel": return q.edit_message_text(F("Payment Cancelled!"))
  return addbal_cb(q, int(d.split("_")[1]))
 if d.startswith("chk_"):
  p = DB.get("pay", {}).get(d[4:])
  if not p: return q.answer(F("Order Not Found!"), show_alert=True)
  return q.answer(F(f"Order {d[4:]} Still Pending! Pay And Send /paydone"), show_alert=True)
 if d == "cmd": q.edit_message_text(cmds(), reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Back", callback_data="home")]]))
 elif d == "home": q.edit_message_text(F("WuZii Super Chat"), reply_markup=kb())
 elif d == "k":
  q.answer(F("You Got Kidnapped!"), show_alert=True)
  try: q.edit_message_text(F("Kidnap Karlo\n\nYou Have Been Kidnapped By Sweet Spy!\nNow You Are In My Group!\nCheck /bal To See Your Reward!"), reply_markup=kb())
  except: pass
def main():
 up = Updater(T, use_context=True); dp = up.dispatcher
 H = {"start":start,"help":start,"profile":profile,"rank":rank,"daily":daily,"spin":spin,"ship":ship,"superchat":superchat,"secret":secret,"bal":bal,"bonus":bonus,"upi":upi,"withdraw":withdraw,"approve_withdraw":approve_w,"paydone":paydone,"approve":approve,"addcoin":addcoin,"total":total,"tops":tops,"bcast":bcast,"ban":ban,"unban":unban,"users":users,"give":give,"setcap":setcap,"addbal":addbal,"setqr":setqr,"setupi":setupi,"pin":pin_cmd,"del":del_cmd,"promote":promote_cmd,"demote":demote_cmd,"lock":lock_cmd,"unlock":unlock_cmd,"setpin":setpin_cmd,"depin":depin_cmd,"warn":warn_cmd,"mute":mute_cmd,"unmute":unmute_cmd,"kick":kick_cmd,"purge":purge_cmd,"id":id_cmd,"info":info_cmd,"admins":admins_cmd,"setwelcome":setwelcome_cmd,"setgoodbye":setgoodbye_cmd,"welcome":welcome_cmd,"antilink":antilink_cmd,"spy":spy_cmd,"couple":couple_cmd,"cmsg":cmsg_cmd,"breakup":breakup_cmd,"dream":dream_cmd,"setrules":setrules_cmd,"rules":rules_cmd,"filter":filter_cmd,"filters":filters_cmd,"delfilter":delfilter_cmd,"active":active_cmd,"status":status_cmd,"BioOn":bioon_cmd,"BioOff":biooff_cmd}
 for n,f in H.items(): dp.add_handler(CommandHandler(n,f))
 for n,k in [("rose","rose"),("crystal","crystal"),("gems","gems")]: dp.add_handler(CommandHandler(n, lambda u,c,k=k: gift(u,c,k)))
 for n,k in [("settop","t"),("setpic","w"),("balp","b")]: dp.add_handler(CommandHandler(n, lambda u,c,k=k: setpic(u,c,k)))
 dp.add_handler(CallbackQueryHandler(btn))
 dp.add_handler(MessageHandler(Filters.status_update.new_chat_members, on_new_members))
 dp.add_handler(MessageHandler(Filters.status_update.left_chat_member, on_left_member))
 dp.add_handler(MessageHandler(Filters.group & Filters.text & ~Filters.command, on_group_message), group=0)
 dp.add_handler(MessageHandler(Filters.text & ~Filters.command, on_text))
 threading.Thread(target=lambda: dream_checker(up.bot), daemon=True).start()
 up.start_polling(); print("RUNNING FINAL FIXED"); up.idle()
if __name__ == "__main__": main()
