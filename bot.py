import sys, types
try:
 import imghdr
except:
 m = types.ModuleType("imghdr")
 m.what = lambda f, h=None: None
 sys.modules["imghdr"] = m

import os,json,time,threading,random,string
from telegram import*
from telegram.ext import*
T=os.getenv("TOKEN");A=7088023034;O="@ownersween";G="https://t.me/+9pacVks3-1djZWE1"
def F(s):
 o=""
 for ch in str(s):
  if 'A'<=ch<='Z':o+=chr(0x1D5A0+ord(ch)-65)
  elif 'a'<=ch<='z':o+=chr(0x1D5BA+ord(ch)-97)
  elif '0'<=ch<='9':o+=chr(0x1D7CE+ord(ch)-48)
  else:o+=ch
 return o
try:DB=json.load(open("db.json"))
except:DB={"u":{},"g":{},"s":{"w":None,"t":None,"b":None,"cap":None,"qr":None,"upi":None},"se":{},"wr":{},"be":0,"st":0,"tmp":{},"pay":{}}
if "tmp" not in DB:DB["tmp"]={}
if "pay" not in DB:DB["pay"]={}
def sv():json.dump(DB,open("db.json","w"))
def gu(i):
 i=str(i);return DB["u"].setdefault(i,{"n":"","c":0,"sp":0,"r":0,"cr":0,"ge":0,"b":0,"bl":0,"bu":0,"ce":0,"sr":0,"upi":"","ld":0,"st":0,"sd":"","ban":0})
def cash(i):u=gu(i);return u["ce"]+u["b"]
def lv(c):
 for l,(a,t) in enumerate([(100,"Newbie"),(300,"Rising Star"),(600,"Super Star"),(1000,"Queen/King"),(2000,"Legend")]):
  if c<a:return l,a-c,t
 return 5,0,"Sweet Spy Legend"
def rk(i):s=sorted(DB["u"].items(),key=lambda x:x[1]["ce"]+x[1]["b"],reverse=True);return next((j+1 for j,(k,_) in enumerate(s) if k==str(i)),len(s)+1)
def kb():return InlineKeyboardMarkup([[InlineKeyboardButton(F("K💖 ᴋɪᴅɴᴀᴘ ᴋᴀʀʟᴏ 💫"),callback_data="k")],[InlineKeyboardButton("🧿wner",url=f"https://t.me/{O[1:]}"),InlineKeyboardButton("🌍 Group",url=G)],[InlineKeyboardButton(F("Command"),callback_data="cmd")]])
def cmds():return F("/start - start 🌷\n/profile - profile pfp ke saath 💖\n/rank - top 10 rank 🌟\n/daily - roz free gems 💎\n/spin - spin karke jeeto 🎐\n/ship - jodi banao 💌\n/superchat - PIN 2 min 📌\n/rose - rose gift 🌹\n/crystal - crystal gift ✨\n/gems - gems gift 💎\n/secret - secret msg 👀\n/bal - balance 💸\n/bonus - bonus 🍀\n/addbal - add coins 💳\n/upi - save UPI 💳\n/withdraw - withdraw min 100 🧿\n/tops - top 10 🏆\n/paydone - coin add 🍁\n/total - admin total 🌍\n/bcast - admin broadcast 🔥")

def start(u,c):
 v=gu(u.effective_user.id);v["n"]=u.effective_user.first_name;sv()
 if c.args and c.args[0]=="addbal":return addbal(u,c)
 cap=DB["s"].get("cap")
 if cap:t=cap.replace("{name}",u.effective_user.first_name)
 else:
  t=F(f"Hello {u.effective_user.first_name}... Welcome To\nWuZii\n\nI'm Your Cute Bot\nTap /start For Fun\n\n/superchat /rose /crystal\n/gems /secret /ship\nKaro And Make Friends\n\n/superchat 10 Hello - PIN 2 Min\n/rose 5 | /crystal 5 | /gems 5\n/secret Hi")
  t="🌸 "+t+" ♡"
 p=DB["s"]["w"]
 return c.bot.send_photo(u.effective_chat.id,p,caption=t,reply_markup=kb()) if p else u.message.reply_text(t,reply_markup=kb())
def setcap(u,c):
 if u.effective_user.id!=A:return u.message.reply_text("Only Admin!")
 if not c.args:return u.message.reply_text("Usage: /setcap Hello {name} Welcome")
 DB["s"]["cap"]=" ".join(c.args);sv();u.message.reply_text("Caption Saved!")
def setqr(u,c):
 if u.effective_user.id!=A or not u.message.reply_to_message or not u.message.reply_to_message.photo:return u.message.reply_text("Reply To QR Photo + /setqr")
 DB["s"]["qr"]=u.message.reply_to_message.photo[-1].file_id;sv();u.message.reply_text("QR Saved! ✅")
def setupi(u,c):
 if u.effective_user.id!=A or not c.args:return u.message.reply_text("Usage: /setupi 9876@paytm")
 DB["s"]["upi"]=c.args[0];sv();u.message.reply_text(f"UPI Saved: {c.args[0]}")

def profile(u,c):
 t=u.message.reply_to_message.from_user if u.message.reply_to_message else u.effective_user;v=gu(t.id);v["n"]=t.first_name;sv();ca=cash(t.id);l,r,ti=lv(ca);k=rk(t.id)
 x=F(f"{t.first_name} - Profile 💌\nCash:{ca} Rs 🌷\nRose:{v['r']} Gems:{v['ge']} Crystal:{v['cr']} Bonus:{v['b']} Locked:{v['bl']} Coins:{v['c']}\nLevel:{l}-{ti}\nRank:#{k}\nNext:{r} Rs") if r else F(f"{t.first_name} - Profile 💌\nCash:{ca} Rs 🌷\nRose:{v['r']} Gems:{v['ge']} Crystal:{v['cr']} Bonus:{v['b']} Locked:{v['bl']} Coins:{v['c']}\nLevel:{l}-{ti}\nRank:#{k}\nMax Level!")
 try:
  ph=c.bot.get_user_profile_photos(t.id,limit=1)
  if ph.total_count:return c.bot.send_photo(u.effective_chat.id,ph.photos[0][-1].file_id,caption=x)
 except:pass
 u.message.reply_text(x)
def bal(u,c):
 t=u.message.reply_to_message.from_user if u.message.reply_to_message else u.effective_user;v=gu(t.id);v["n"]=t.first_name;sv()
 x=F(f"{t.first_name} - Balance 💌\nCash:{cash(t.id)} Rs 🌷\nRose:{v['r']} Crystal:{v['cr']} Gems:{v['ge']} Bonus:{v['b']} Locked:{v['bl']} ({v['sr']}/10) Coins:{v['c']}\n/withdraw <amt> Min 100 Rs")
 p=DB["s"]["b"]
 return c.bot.send_photo(u.effective_chat.id,p,caption=x) if p else u.message.reply_text(x)
def rank(u,c):
 t=u.message.reply_to_message.from_user if u.message.reply_to_message else u.effective_user;gu(t.id)["n"]=t.first_name;sv();ca=cash(t.id);l,r,ti=lv(ca);s=sorted(DB["u"].items(),key=lambda x:x[1]["ce"]+x[1]["b"],reverse=True)[:10];m=["🥇","🥈","🥉","4️⃣","5️⃣","6️⃣","7️⃣","8️⃣","9️⃣","🔟"];x=F("TOP 10 RANK 🌟\n")
 for j,(k,d) in enumerate(s):x+=f"{m[j]} {d['n']} - {d['ce']+d['b']} Rs - Lv{lv(d['ce']+d['b'])[0]}\n"
 x+=F(f"\n{t.first_name} Rank #{rk(t.id)} | Lv{l}-{ti} | Cash:{ca} Rs | Next:{r} Rs");u.message.reply_text(x)
def daily(u,c):
 v=gu(u.effective_user.id);v["n"]=u.effective_user.first_name;n=time.time()
 if n-v["ld"]<86400:return u.message.reply_text(F(f"Already Taken! Come After {int((86400-(n-v['ld']))//3600)}h"))
 v["ld"]=n;v["ge"]+=2;v["ce"]+=2;sv();u.message.reply_text(F(f"DAILY REWARD! 💎\n+2 Gems! Total:{v['ge']}\nCome Tomorrow! 🌷"))
def spin(u,c):
 v=gu(u.effective_user.id);v["n"]=u.effective_user.first_name;t=time.strftime("%Y-%m-%d")
 if v["sd"]!=t:v["st"]=0;v["sd"]=t
 if v["st"]>=3:return u.message.reply_text(F("Today 3 Spin Finished!"))
 v["st"]+=1;p=random.choice([("1 Rose","r",1,2),("2 Gems","ge",2,2),("1 Crystal","cr",1,1),("5 Coins","c",5,0),("Nothing","x",0,0),("2 Rose","r",2,4)])
 if p[1]!="x":v[p[1]]+=p[2]
 if p[1] in ("r","ge","cr"):v["ce"]+=p[3]
 sv();u.message.reply_text(F(f"SPIN! 🎐\nYou Got: {p[0]}! Left:{3-v['st']}/3"))
def ship(u,c):
 if not u.message.reply_to_message and not c.args:return u.message.reply_text(F("Reply And Type /ship"))
 n2=u.message.reply_to_message.from_user.first_name if u.message.reply_to_message else c.args[0];n1=u.effective_user.first_name;pc=50+(hash(n1+n2)%50)
 m="Perfect Couple! Marry Now!" if pc>90 else "Very Good Couple!" if pc>70 else "You Can Try!" if pc>50 else "Just Stay Friends!"
 u.message.reply_text(F(f"SHIP! 💌\n{n1} x {n2} = {pc}% Match!\n{m}"))

# ADDBAL - ADS GRAM jaisa
def addbal(u,c):
 if u.effective_chat.type!="private":
  return u.message.reply_text(F("This Command Works Only In PM 💌"),reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("💌 PM Me",url=f"https://t.me/{c.bot.username}?start=addbal")]]))
 v=gu(u.effective_user.id)
 kb2=InlineKeyboardMarkup([[InlineKeyboardButton("₹100",callback_data="add_100"),InlineKeyboardButton("₹250",callback_data="add_250")],[InlineKeyboardButton("₹500",callback_data="add_500"),InlineKeyboardButton("₹1000",callback_data="add_1000")],[InlineKeyboardButton("◀ Back",callback_data="home"),InlineKeyboardButton("✏ Custom Amount",callback_data="add_custom")]])
 u.message.reply_text(F(f"Add Funds via UPI 🌷\nBalance: {v['c']} Coins 💌\n\nChoose a top-up amount below or enter custom amount (Rs 10 - 50000):"),reply_markup=kb2)
def addbal_cb(q,amt):
 oid="WG_"+ "".join(random.choices(string.ascii_uppercase+string.digits,k=8))
 DB.setdefault("pay",{})[oid]={"uid":q.from_user.id,"amt":amt,"s":"wait"};sv()
 UPI=DB["s"].get("upi") or "9876@paytm"
 txt=F(f"Scan & Pay via UPI 💌\nOrder ID: {oid}\nExact Amount: Rs {amt}.00\nWallet Credit: {amt} Coins\n\nPay on UPI: {UPI}\nAfter Payment Send:\n/paydone {oid} <UTR>")
 try:q.bot.send_message(A,F(f"New Payment! 💌\n{q.from_user.first_name}\nRs {amt}\nOrder: {oid}\nWaiting for Paydone..."))
 except:pass
 qr=DB["s"].get("qr")
 if qr:
  try:q.bot.send_photo(q.from_user.id,qr,caption=txt,reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Check Status",callback_data=f"chk_{oid}")]]));return
  except:pass
 q.edit_message_text(txt,reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Check Status",callback_data=f"chk_{oid}")]]))
def on_text(u,c):
 if u.effective_chat.type!="private":return
 uid=str(u.effective_user.id)
 if DB.get("tmp",{}).get(uid)=="custom":
  if not u.message.text.isdigit():return u.message.reply_text(F("Send Only Number e.g. 100"))
  amt=int(u.message.text)
  if amt<10 or amt>50000:return u.message.reply_text(F("Amount 10 - 50000 Only!"))
  del DB["tmp"][uid];sv()
  oid="WG_"+ "".join(random.choices(string.ascii_uppercase+string.digits,k=8))
  DB.setdefault("pay",{})[oid]={"uid":u.effective_user.id,"amt":amt,"s":"wait"};sv()
  UPI=DB["s"].get("upi") or "9876@paytm"
  txt=F(f"Scan & Pay via UPI 💌\nOrder ID: {oid}\nExact Amount: Rs {amt}.00\nWallet Credit: {amt} Coins\n\nPay on UPI: {UPI}\nAfter Payment Send:\n/paydone {oid} <UTR>")
  qr=DB["s"].get("qr")
  if qr:
   try:return c.bot.send_photo(u.effective_chat.id,qr,caption=txt)
   except:pass
  return u.message.reply_text(txt)

def paydone(u,c):
 if len(c.args)<2:return u.message.reply_text(F("/paydone <OrderID> <UTR>  OR  /paydone <UTR> <Amt>"))
 # Naya: /paydone WG_XXX UTR
 if c.args[0].startswith("WG_"):
  p=DB.get("pay",{}).get(c.args[0])
  if not p:return u.message.reply_text(F("Order Not Found!"))
  amt=p["amt"];u.message.reply_text(F(f"Request Sent! Order:{c.args[0]} Amt:{amt} Rs Coins:{amt} Pending"))
  try:c.bot.send_message(A,F(f"PAYDONE!\n{u.effective_user.first_name}\nID:{u.effective_user.id}\nOrder:{c.args[0]} UTR:{c.args[1]}\nAmt:{amt} Rs Coins:{amt}\n/approve {u.effective_user.id} {amt}"))
  except:pass
  return
 try:a=int(c.args[1])
 except:return
 if a<10:return u.message.reply_text(F("Minimum 10 Rs!"))
 co=a+(5 if a==50 else 20 if a==100 else 0);u.message.reply_text(F(f"Request Sent! Amt:{a} Rs Coins:{co} Pending"))
 try:c.bot.send_message(A,F(f"COIN REQUEST!\n{u.effective_user.first_name}\nID:{u.effective_user.id}\nUTR:{c.args[0]}\nAmt:{a} Rs Coins:{co}\n/approve {u.effective_user.id} {co}"))
 except:pass
def approve(u,c):
 if u.effective_user.id!=A or len(c.args)<2:return
 v=gu(c.args[0]);v["c"]+=int(c.args[1]);sv();u.message.reply_text(F(f"Approved! +{c.args[1]} Coins! Total:{v['c']}"))
 try:c.bot.send_message(int(c.args[0]),F(f"{c.args[1]} Coins Added! Total:{v['c']}"))
 except:pass
# ADDCOIN - Ab Bonus (Locked) me jayega
def addcoin(u,c):
 if u.effective_user.id!=A or len(c.args)<2:return u.message.reply_text("Usage: /addcoin <id> <amt>")
 v=gu(c.args[0]);amt=int(c.args[1]);v["bl"]+=amt;sv()
 u.message.reply_text(F(f"Done! +{amt} Rs Locked Bonus Added!\nUser Needs 10 Superchat To Unlock! 🌷"))
 try:c.bot.send_message(int(c.args[0]),F(f"💌 You Got {amt} Rs Locked Bonus! 🌷\nDo 10 Superchat To Unlock!\nCheck /bonus"))
 except:pass

def superchat(u,c):
 if u.effective_chat.type=="private" or len(c.args)<2:return u.message.reply_text(F("/superchat 10 Hello"))
 try:a=int(c.args[0])
 except:return
 if a<10:return u.message.reply_text(F("Minimum 10 Rs!"))
 msg=" ".join(c.args[1:]);s=gu(u.effective_user.id);s["n"]=u.effective_user.first_name;ad=u.effective_user.id==A
 if not ad:
  if s["c"]<a:return u.message.reply_text(F(f"Coins Low! You Have:{s['c']}"))
  s["c"]-=a;s["sp"]+=a
 tg=u.message.reply_to_message.from_user if u.message.reply_to_message else None
 if tg:
  us,ow,bo=a*5//10,a*2//10,a-a*5//10-a*2//10;t=gu(tg.id);t["n"]=tg.first_name;t["sr"]+=1
  if ad:t["bl"]+=us
  else:t["ce"]+=us
  # BONUS UNLOCK - 10 Superchat pe
  if t["sr"]>=10 and t["bl"]:
   t["b"]+=t["bl"];t["bu"]+=t["bl"];t["bl"]=0;t["sr"]=0
   try:c.bot.send_message(tg.id,F(f"💌 Bonus Unlocked! 🌷\nYour Locked Bonus Is Now Unlocked!\nUse /bal To See"))
   except:pass
 else:us,ow,bo=0,a*7//10,a-a*7//10
 DB["g"].setdefault(str(u.effective_chat.id),{"e":0})["e"]+=ow;DB["be"]+=bo;DB["st"]+=1;sv()
 if tg:txt=F(f"💌 SUPER CHAT 🌷\n{u.effective_user.first_name} Sent {a} Rs Superchat To {tg.first_name} 💌\n\"{msg}\"\nUse /bal To See 🌷")
 else:txt=F(f"💌 SUPER CHAT 🌷\n{u.effective_user.first_name} Sent {a} Rs Superchat 💌\n\"{msg}\"\nUse /bal To See 🌷")
 try:
  m=u.message.reply_text(txt);c.bot.pin_chat_message(u.effective_chat.id,m.message_id)
  threading.Thread(target=lambda:(time.sleep(120),c.bot.unpin_chat_message(u.effective_chat.id,m.message_id)),daemon=True).start()
 except:pass
def gift(u,c,k):
 if not u.message.reply_to_message or not c.args or not c.args[0].isdigit():return u.message.reply_text(F(f"Reply And Type /{k} 5"))
 n=int(c.args[0]);tg=u.message.reply_to_message.from_user;s=gu(u.effective_user.id);P={"rose":(5,2,1,2),"crystal":(3,1,1,1),"gems":(2,1,0,1)}[k];pr,ue,oe,be=P
 if u.effective_user.id!=A:
  if s["c"]<n*pr:return u.message.reply_text(F(f"Need {n*pr} Coins!"))
  s["c"]-=n*pr
 t=gu(tg.id);t["n"]=tg.first_name;t["ce"]+=n*ue;t[{"rose":"r","crystal":"cr","gems":"ge"}[k]]+=n;DB["g"].setdefault(str(u.effective_chat.id),{"e":0})["e"]+=n*oe;DB["be"]+=n*be;sv()
 u.message.reply_text(F(f"💌 {u.effective_user.first_name} Gave {n} {k} To {tg.first_name}! 🌹"))
def secret(u,c):
 if u.effective_chat.type=="private" or not u.message.reply_to_message or not c.args:return u.message.reply_text(F("Reply And Type /secret I Like You"))
 tg=u.message.reply_to_message.from_user
 if tg.id==u.effective_user.id:return u.message.reply_text(F("Cannot Send To Yourself!"))
 sid="".join(random.choices(string.ascii_letters+string.digits,k=10));DB["se"][sid]={"f":u.effective_user.first_name,"t":tg.first_name,"tid":tg.id,"m":" ".join(c.args)};sv()
 try:c.bot.delete_message(u.effective_chat.id,u.message.message_id)
 except:pass
 u.message.reply_text(F(f"{tg.first_name}, Someone Sent A Secret Message 💌"),reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton(F("See Secret Message"),callback_data=f"s_{sid}")]]))
def bonus(u,c):
 t=u.message.reply_to_message.from_user if u.message.reply_to_message else u.effective_user;v=gu(t.id);u.message.reply_text(F(f"{t.first_name} - BONUS 🍀\nLocked:{v['bl']} Rs 🌷\nUnlocked:{v['bu']} Rs\n{'▓'*v['sr']+'░'*(10-v['sr'])} {v['sr']}/10 Superchat\nNeed {10-v['sr']} More To Unlock!"))
def upi(u,c):
 if not c.args:return u.message.reply_text(F("/upi 9876@paytm"))
 v=gu(u.effective_user.id);v["upi"]=c.args[0];sv();u.message.reply_text(F(f"UPI Saved: {c.args[0]}"))
def withdraw(u,c):
 v=gu(u.effective_user.id);ca=cash(u.effective_user.id)
 if not c.args or not c.args[0].isdigit():return u.message.reply_text(F("/withdraw 150"))
 a=int(c.args[0])
 if a<100:return u.message.reply_text(F("Minimum Withdraw 100 Rs!"))
 if a>ca:return u.message.reply_text(F(f"Low Balance! You Have:{ca} Rs"))
 if not v["upi"]:return u.message.reply_text(F("First Save /upi"))
 DB["wr"][str(u.effective_user.id)]={"a":a,"n":u.effective_user.first_name,"u":v["upi"],"s":"p"};sv();u.message.reply_text(F(f"Request Sent! {a} Rs - {v['upi']} Pending"))
 try:c.bot.send_message(A,F(f"WITHDRAW!\n{u.effective_user.first_name}\nID:{u.effective_user.id}\nAmt:{a} Rs UPI:{v['upi']}\n/approve_withdraw {u.effective_user.id} {a}"))
 except:pass
def approve_w(u,c):
 if u.effective_user.id!=A or len(c.args)<2:return
 r=DB["wr"].get(c.args[0])
 if not r:return u.message.reply_text(F("No Request!"))
 v=gu(c.args[0]);a=int(c.args[1]);t=min(v["b"],a);v["b"]-=t;v["ce"]=max(0,v["ce"]-(a-t));r["s"]="ok";sv();u.message.reply_text(F(f"Approved {a} Rs - {r['u']}"))
def tops(u,c):
 s=sorted(DB["u"].items(),key=lambda x:x[1]["ce"],reverse=True)[:10];m=["🥇","🥈","🥉","4️⃣","5️⃣","6️⃣","7️⃣","8️⃣","9️⃣","🔟"];x=F("TOP 10 🌟\n")
 for j,(k,d) in enumerate(s):x+=f"{m[j]} {d['n']} - {d['ce']} Rs\n"
 p=DB["s"]["t"]
 return c.bot.send_photo(u.effective_chat.id,p,caption=x) if p else u.message.reply_text(x)
def setpic(u,c,k):
 if u.effective_user.id!=A or not u.message.reply_to_message or not u.message.reply_to_message.photo:return u.message.reply_text(F("Reply To A Photo!"))
 DB["s"][k]=u.message.reply_to_message.photo[-1].file_id;sv();u.message.reply_text(F("Saved!"))
def total(u,c):
 if u.effective_user.id!=A:return
 u.message.reply_text(F(f"TOTAL 🌍\nUsers:{len(DB['u'])}\nSuper:{DB['st']}\nBot Earn:{DB['be']} Rs"))
def bcast(u,c):
 if u.effective_user.id!=A:return u.message.reply_text("Only Admin!")
 if u.message.reply_to_message:
  r=u.message.reply_to_message;sent=0
  for uid in list(DB["u"].keys()):
   try:c.bot.copy_message(int(uid),r.chat_id,r.message_id);sent+=1
   except:pass
  return u.message.reply_text(f"Broadcast Done! Sent: {sent}")
 if not c.args:return u.message.reply_text("Reply to any msg + /bcast")
 msg=" ".join(c.args);sent=0
 for uid in list(DB["u"].keys()):
  try:c.bot.send_message(int(uid),f"🍁 {msg}");sent+=1
  except:pass
 u.message.reply_text(f"Broadcast Done! Sent: {sent}")
def ban(u,c):
 if u.effective_user.id!=A:return u.message.reply_text("Only Admin!")
 if len(c.args)<1:return u.message.reply_text("Usage: /ban <id>")
 v=gu(c.args[0]);v["ban"]=1;sv();u.message.reply_text(f"Banned! ID: {c.args[0]}")
def unban(u,c):
 if u.effective_user.id!=A:return u.message.reply_text("Only Admin!")
 if len(c.args)<1:return u.message.reply_text("Usage: /unban <id>")
 v=gu(c.args[0]);v["ban"]=0;sv();u.message.reply_text(f"Unbanned! ID: {c.args[0]}")
def users(u,c):
 if u.effective_user.id!=A:return u.message.reply_text("Only Admin!")
 u.message.reply_text(f"Total Users: {len(DB['u'])}")
def give(u,c):
 if u.effective_user.id!=A:return u.message.reply_text("Only Admin!")
 if len(c.args)<3:return u.message.reply_text("Usage: /give <id> rose 10")
 v=gu(c.args[0]);k={"rose":"r","gems":"ge","crystal":"cr","coins":"c"}.get(c.args[1].lower())
 if not k:return u.message.reply_text("Use: rose / gems / crystal / coins")
 v[k]+=int(c.args[2]);sv();u.message.reply_text(f"Done! Gave {c.args[2]} {c.args[1]} to {c.args[0]}")
def btn(u,c):
 q=u.callback_query;d=q.data
 if d.startswith("s_"):
  s=DB["se"].get(d[2:])
  if not s:return q.answer(F("Expired!"),show_alert=True)
  if q.from_user.id!=s["tid"]:return q.answer(F(f"Only {s['t']} Can Read!"),show_alert=True)
  return q.answer(F(f"Secret From {s['f']}\n\n{s['m']}"),show_alert=True)
 if d.startswith("add_"):
  if d=="add_custom":
   DB["tmp"][str(q.from_user.id)]="custom";sv();return q.edit_message_text(F("Enter Top-Up Amount (Rs)\nSend amount between 10 and 50000 (e.g. 10):"))
  if d=="add_cancel":return q.edit_message_text(F("Payment Cancelled!"))
  return addbal_cb(q,int(d.split("_")[1]))
 if d.startswith("chk_"):
  p=DB.get("pay",{}).get(d[4:])
  if not p:return q.answer(F("Order Not Found!"),show_alert=True)
  return q.answer(F(f"Order {d[4:]} Still Pending! Pay & Send /paydone"),show_alert=True)
 if d=="cmd":q.edit_message_text(cmds(),reply_markup=InlineKeyboardMarkup([[InlineKeyboardButton("Back",callback_data="home")]]))
 elif d=="home":q.edit_message_text(F("Otashi Super Chat"),reply_markup=kb())
 elif d=="k":
  q.answer(F("You Got Kidnapped!"),show_alert=True)
  try:q.edit_message_text(F("Kidnap Karlo\n\nYou Have Been Kidnapped By Sweet Spy!\nNow You Are In My Group!\nCheck /bal To See Your Reward!"),reply_markup=kb())
  except:pass
def main():
 up=Updater(T,use_context=True);dp=up.dispatcher
 H={"start":start,"help":start,"profile":profile,"rank":rank,"daily":daily,"spin":spin,"ship":ship,"superchat":superchat,"secret":secret,"bal":bal,"bonus":bonus,"upi":upi,"withdraw":withdraw,"approve_withdraw":approve_w,"paydone":paydone,"approve":approve,"addcoin":addcoin,"total":total,"tops":tops,"bcast":bcast,"ban":ban,"unban":unban,"users":users,"give":give,"setcap":setcap,"addbal":addbal,"setqr":setqr,"setupi":setupi}
 for n,f in H.items():dp.add_handler(CommandHandler(n,f))
 for n,k in [("rose","rose"),("crystal","crystal"),("gems","gems")]:dp.add_handler(CommandHandler(n,lambda u,c,k=k:gift(u,c,k)))
 for n,k in [("settop","t"),("setpic","w"),("balp","b")]:dp.add_handler(CommandHandler(n,lambda u,c,k=k:setpic(u,c,k)))
 dp.add_handler(CallbackQueryHandler(btn));dp.add_handler(MessageHandler(Filters.text & ~Filters.command,on_text));up.start_polling();print("RUNNING MINI");up.idle()
if __name__=="__main__":main()
