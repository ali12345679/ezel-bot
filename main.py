import os,random,time,datetime
from telegram import *
from telegram.ext import *
from telegram.constants import ChatType
TOKEN=os.getenv("TOKEN");DEV=998413965
VERSION="EZEL V13";CHANNEL="https://t.me/AALlliiiiiiii"
chats=set();locks={};warns={};welcomes={};users={}
whispers={};pending={};ranks={};replies={}
reply_state={};contacts={};members={};flood={}
couples={};quiz_ans={}
LEVELS={"زاحف":0,"كلب":0,"حمار":0,"خروف":0,"قرد":0,"بومة":0,"مطي":0,"مميز":1,"ادمن":2,"مدير":3,"مالك":4,"مطور":5};BAD=["كلمة_ممنوعة1","كلمة_ممنوعة2"
                                                                                                                      ]
FUN={"نغزة":("نغز","👉"),"نغز":("نغز","👉"),
"غمزة":("غمز","😉"),"بوسة":("باس","💋"),
"حضن":("حضن","🤗"),"صفع":("صفع","✋"),
"ضرب":("ضرب","👊"),"قتل":("قتل","🔫"),
"جلد":("جلد","🪢"),"خطف":("خطف","🥷"),
"عض":("عض","🦷"),"ركل":("ركل","🦵"),
"دعس":("دعس","👟"),"حب":("حب","❤️"),
"عشق":("عشق","😍"),"وردة":("عطى وردة ل","🌹"),
"قهوة":("عزم عالقهوة","☕"),"سلام":("سلّم على","🤝")}
PH=["ذوقك جبر خاطري 🤍","حضورك لحاله هيبة 👑",
"بعض الناس وجودهم عيد 🎉","القلب يعرف صاحبه 💙",
"ضحكتك ترد الروح 🌹","هيبتك تسبق اسمك 🦁",
"انت مو عادي، انت استثناء ⭐","وجهك فال خير 🌙"]
def gu(u):
 if u.id not in users:users[u.id]={"coins":100,
  "points":0,"avatar":"😎","skin":"⬜ عادي",
  "gift":0,"msgs":0,"name":u.first_name,"premium":""}
 users[u.id]["name"]=u.first_name;return users[u.id]
def rank_of(i):
 return "المطور الاساسي" if i==DEV else ranks.get(i,("عضو",""))[0]
def men(u):
 n=u.first_name.replace("[","").replace("]","")
 return f"[{n}](tg://user?id={u.id})"
def tg(u):
 r=u.message.reply_to_message
 return r.from_user if r else None
async def level(u,c):
 uid=u.effective_user.id
 lv=5 if uid==DEV else LEVELS.get(rank_of(uid),0)
 if u.effective_chat.type!=ChatType.PRIVATE:
  try:
   m=await c.bot.get_chat_member(u.effective_chat.id,uid)
   if m.status=="creator":lv=max(lv,4)
   elif m.status=="administrator":lv=max(lv,3)
  except Exception:pass
 return lv
def kb(rows):return InlineKeyboardMarkup(rows)
def B(t,d=None,url=None):
 return InlineKeyboardButton(t,callback_data=d,url=url)
def world_kb():return kb([[B("🎮 الالعاب","games"),
 B("👤 حسابي","account")],[B("😎 الافاتار","avatar"),
 B("🎨 السكن","skin")],[B("🎁 هدية","daily"),
 B("🏆 الاغنياء","top")]])
def games_kb():return kb([[B("🎲 نرد","dice"),
 B("🏁 سباق","race")],[B("❓ اسئلة","quiz"),
 B("✂️ حجر ورقة","rps")],[B("🔙 رجوع","world")]])
def menu():return (f"📜 اوامر {VERSION}\n\n"
 "🌍 عالم ايزل - 🎮 العاب - اصدار - سورس\n"
 "🆔 ايدي - معلوماتي - رسائلي - جهاتي\n"
 "ج - حظي - شخصيتي - نسبة الحب بالرد\n"
 "💍 زواج - طلاق - خطوبة - زوجتي\n"
 "👉 نغزة غمزة بوسة حضن صفع بالرد\n"
 "تفعيل - تاك - اضف رد - الردود - المطور\n"
 "م1 ادارة - م2 حماية - م3 ترفيه")
def created(uid):
 D=datetime.date
 a=[(10000000,D(2013,9,1)),(100000000,D(2015,2,1)),
 (300000000,D(2017,4,1)),(700000000,D(2019,5,1)),
 (998413965,D(2020,3,10)),(1500000000,D(2021,6,1)),
 (5000000000,D(2022,8,1)),(7000000000,D(2024,3,1)),
 (9000000000,D(2026,1,1))]
 for (i1,d1),(i2,d2) in zip(a,a[1:]):
  if i1<=uid<=i2:
   r=(uid-i1)/(i2-i1)
   return str(d1+datetime.timedelta(days=(d2-d1).days*r))+" ~"
 return str(a[-1][1])+" ~"
async def send_id(u,c,user):
 d=gu(user);bio=""
 try:bio=(await c.bot.get_chat(user.id)).bio or ""
 except Exception:pass
 ph=await c.bot.get_user_profile_photos(user.id,limit=1)
 x,y=random.sample(PH,2)
 cap=(x+f"\n• NAME ↪ {user.first_name}\n• ID ↪ {user.id}\n"
  f"• USE ↪ @{user.username or 'لا يوجد'}\n"
  f"• STA ↪ {rank_of(user.id)}\n• CR ↪ {created(user.id)}\n"
  f"• MSG ↪ {d['msgs']}\n• Photos ↪ {ph.total_count}\n"+y)
 if bio:cap+="\n"+bio
 k=kb([[B(user.first_name,url=f"tg://user?id={user.id}")],
  [B("قناتي 📢",url=CHANNEL)]])
 if ph.total_count:
  await u.message.reply_photo(ph.photos[0][-1].file_id,
   caption=cap,reply_markup=k)
 else:await u.message.reply_text(cap,reply_markup=k)
async def start(u,c):
 chats.add(u.effective_chat.id);gu(u.effective_user)
 if c.args and c.args[0].startswith("wh_"):
  try:
   _,a,b=c.args[0].split("_")
   pending[u.effective_user.id]=(int(a),int(b))
   await u.message.reply_text("اكتب همستك هنا 🤫");return
  except Exception:pass
 await u.message.reply_text(f"اهلا فيك بعالم EZEL 🌍\n{VERSION}",
  reply_markup=kb([[B("➕ اضفني لمجموعتك",
  url=f"https://t.me/{c.bot.username}?startgroup=true")],
  [B("🌍 عالم ايزل","world")],[B("قناتي 📢",url=CHANNEL)]]))
async def buttons(u,c):
 q=u.callback_query
 if q.data.startswith("wh_"):
  w=whispers.get(q.data[3:])
  if not w:await q.answer("انتهت الهمسة",show_alert=True)
  elif q.from_user.id in(w[0],w[1]):
   await q.answer(w[2],show_alert=True)
  else:await q.answer("هذه الهمسة ليست لك 😡",show_alert=True)
  return
 await q.answer();user=q.from_user;d=gu(user);x=q.data
 if x=="world":await q.message.reply_text("🌍 عالم ايزل",reply_markup=world_kb())
 elif x=="games":await q.message.reply_text("🎮 اختار لعبة",reply_markup=games_kb())
 elif x=="account":
  await q.message.reply_text(f"{d['avatar']} {user.first_name}\n"
   f"🏅 {rank_of(user.id)}\n🎨 {d['skin']}\n"
   f"🪙 {d['coins']} 🏆 {d['points']} 💬 {d['msgs']}")
 elif x=="top":
  top=sorted(users.values(),key=lambda z:z["coins"],reverse=True)[:10]
  await q.message.reply_text("🏆 الاغنياء\n"+"\n".join(
   f"{z['avatar']} {z['name']}: {z['coins']}🪙" for z in top))
 elif x=="daily":
  if time.time()-d["gift"]<86400:
   await q.message.reply_text("اخدت هديتك اليوم 🎁")
  else:
   d["gift"]=time.time();a=random.randint(50,200);d["coins"]+=a
   await q.message.reply_text(f"🎁 ربحت {a} عملة")
 elif x=="avatar":
  await q.message.reply_text("اختار افاتارك 😎",reply_markup=kb(
   [[B(a,f"av_{i}")] for i,a in enumerate(
   ["😎","🥷","🦁","🐺","👑","🔥","💀","🤖"])]))
 elif x.startswith("av_"):
  d["avatar"]=["😎","🥷","🦁","🐺","👑","🔥","💀","🤖"][int(x[3:])]
  await q.message.reply_text(f"صار افاتارك {d['avatar']} ✅")
 elif x=="skin":
  sk=[("عادي","⬜",0),("ذهبي","🟨",200),("احمر","🟥",300),
   ("ازرق","🟦",300),("اسطوري","🌈",1000)]
  await q.message.reply_text("اختار سكنك 🎨",reply_markup=kb(
   [[B(f"{e} {n} - {p}🪙",f"sk_{i}")] for i,(n,e,p) in enumerate(sk)]))
 elif x.startswith("sk_"):
  sk=[("عادي","⬜",0),("ذهبي","🟨",200),("احمر","🟥",300),
   ("ازرق","🟦",300),("اسطوري","🌈",1000)]
  n,e,p=sk[int(x[3:])]
  if d["coins"]<p:await q.message.reply_text("عملاتك ما بتكفي ❌")
  else:
   d["coins"]-=p;d["skin"]=f"{e} {n}"
   await q.message.reply_text(f"صار سكنك {e} {n} ✅")
 elif x=="dice":
  n=random.randint(1,6);d["coins"]+=n*10
  await q.message.reply_text(f"🎲 طلعلك {n} وربحت {n*10}🪙")
 elif x=="race":
  a,b=random.randint(1,6),random.randint(1,6)
  if a>b:d["coins"]+=50
  await q.message.reply_text(f"🏁 انت {a} - البوت {b}\n"+
   ("ربحت 50🪙" if a>b else "خسرت 😅" if a<b else "تعادل"))
 elif x=="rps":
  await q.message.reply_text("اختار:",reply_markup=kb([[
   B("🪨","rps_0"),B("📄","rps_1"),B("✂️","rps_2")]]))
 elif x.startswith("rps_"):
  me=int(x[4:]);bot=random.randint(0,2)
  nm=["🪨","📄","✂️"]
  if (me-bot)%3==1:d["coins"]+=30
  await q.message.reply_text(f"انت {nm[me]} - البوت {nm[bot]}")
 elif x=="quiz":
  qs=[("عاصمة سوريا؟",["حلب","دمشق","حمص"],1),
   ("2+2؟",["3","4","5"],1),("اكبر كوكب؟",["الارض","المريخ","المشتري"],2)]
  qu,op,an=random.choice(qs);quiz_ans[user.id]=an
  await q.message.reply_text("❓ "+qu,reply_markup=kb(
   [[B(o,f"qz_{i}")] for i,o in enumerate(op)]))
 elif x.startswith("qz_"):
  ok=int(x[3:])==quiz_ans.get(user.id,-1)
  if ok:d["coins"]+=40
  await q.message.reply_text("صح ✅ ربحت 40🪙" if ok else "غلط ❌")
async def new_member(u,c):
 inv=u.message.from_user
 for m in u.message.new_chat_members:
  members.setdefault(u.effective_chat.id,{})[m.id]=m.first_name
  if inv and inv.id!=m.id and not m.is_bot:
   contacts[inv.id]=contacts.get(inv.id,0)+1
  await u.message.reply_text(welcomes.get(
   u.effective_chat.id,f"نورت المجموعة {m.first_name} 🌹"))
async def handle(u,c):
 if not u.message or not u.effective_user:return
 chats.add(u.effective_chat.id)
 t=(u.message.text or "").strip();chat=u.effective_chat
 user=u.effective_user;d=gu(user);d["msgs"]+=1
 if chat.type!=ChatType.PRIVATE:
  members.setdefault(chat.id,{})[user.id]=user.first_name
 mention=f"@{user.username}" if user.username else user.first_name
 if t=="بوت":
  await u.message.reply_text(random.choice(
   ["أسمي مو بوت 😡",f"عيني يا {mention}"]));return
 if t.lower() in("ايزل","ezel"):
  await u.message.reply_text(random.choice(
   [f"عيون ايزل يا {mention} 👑",f"عيني يا {mention}"]));return
 if t in("اصدار","الاصدار"):
  await u.message.reply_text(VERSION+" ✅");return
 if t in("سورس","السورس","source"):
  await u.message.reply_text(
   "❊ سورس ايزل الأساسي ❊\n"
   f"❊ الاصدار : {VERSION} ❊\n"
   "❊ المطور الأساسي 👑 ❊\n"
   "❊ اقوى بوت حماية وترفيه ❊",
   reply_markup=kb([[B("المطور الأساسي 👑",
    url=f"tg://user?id={DEV}")],
    [B("قناة السورس 📢",url=CHANNEL)],
    [B("🌍 عالم ايزل","world")]]));return
 if t in FUN:
  x=tg(u)
  if not x:
   await u.message.reply_text(f"رد على الشخص واكتب {t} {FUN[t][1]}")
   return
  v,e=FUN[t]
  await u.message.reply_text(
   f"❊ {men(user)} ❊\n❊ {v} {e} ❊\n❊ {men(x)} ❊",
   parse_mode="Markdown");return
 if t in("زواج","خطوبة"):
  x=tg(u)
  if not x:
   await u.message.reply_text("رد على الشخص واكتب زواج 💍");return
  if x.id==user.id:
   await u.message.reply_text("ما بتتزوج حالك 😂");return
  if user.id in couples or x.id in couples:
   await u.message.reply_text("واحد منكم متزوج اصلا 💍");return
  couples[user.id]=(x.id,x.first_name)
  couples[x.id]=(user.id,user.first_name)
  await u.message.reply_text(
   f"💍 مبروك {t} 💍\n❊ {men(user)} ❊\n❤️\n❊ {men(x)} ❊",
   parse_mode="Markdown");return
 if t=="طلاق":
  if user.id not in couples:
   await u.message.reply_text("انت مو متزوج اصلا 😅");return
  oid,oname=couples.pop(user.id);couples.pop(oid,None)
  await u.message.reply_text(
   f"💔 تم الطلاق\n❊ {user.first_name} ❊\n❊ {oname} ❊");return
 if t in("زوجتي","زوجي","شريكي"):
  if user.id in couples:
   oid,oname=couples[user.id]
   await u.message.reply_text(f"💍 شريكك هو ❊ {oname} ❊")
  else:await u.message.reply_text("ما عندك شريك، اكتب زواج بالرد 💍")
  return
 if t=="نسبة الحب":
  x=tg(u) or user
  p=random.Random(f"{min(user.id,x.id)}-{max(user.id,x.id)}").randint(1,100)
  await u.message.reply_text(
   f"❤️ نسبة الحب بين {user.first_name} و {x.first_name} هي {p}%");return
 if t=="حظي":
  p=random.Random(f"{user.id}-{datetime.date.today()}").randint(1,100)
  await u.message.reply_text(f"🍀 حظك اليوم {p}% يا {user.first_name}")
  return
 if t=="شخصيتي":
  await u.message.reply_text("🧠 شخصيتك: "+random.choice(
   ["قيادي 👑","هادي وغامض 🖤","اجتماعي ومرح 😂",
    "وفي وحنون 🤍","عنيد بس قلبك طيب 🔥"]));return
 if chat.type==ChatType.PRIVATE and user.id in pending and t:
  a,b=pending.pop(user.id);wid=str(random.randint(100000,999999999))
  whispers[wid]=(user.id,a,t)
  await c.bot.send_message(b,"🤫 همسة سرية",
   reply_markup=kb([[B("قراءة الهمسة 🤫","wh_"+wid)]]))
  await u.message.reply_text("تم ارسال الهمسة ✅");return
 if user.id in reply_state and t:
  s=reply_state[user.id]
  if s=="":
   reply_state[user.id]=t
   await u.message.reply_text(f"تمام، شو الرد على: {t} ؟")
  else:
   replies[s]=t;del reply_state[user.id]
   await u.message.reply_text("تمت اضافة الرد بنجاح ✅")
  return
 lock=locks.setdefault(chat.id,set())
 my=await level(u,c)
 adm=my>=2 or chat.type==ChatType.PRIVATE
 if not adm and chat.type!=ChatType.PRIVATE:
  now=time.time();k=(chat.id,user.id)
  flood[k]=[z for z in flood.get(k,[]) if now-z<5]+[now]
  bad=(("flood" in lock and len(flood[k])>5) or
   ("links" in lock and("http" in t or"t.me/" in t)) or
   ("photo" in lock and u.message.photo) or
   ("video" in lock and u.message.video) or
   ("sticker" in lock and u.message.sticker) or
   ("forward" in lock and u.message.forward_origin) or
   ("words" in lock and any(w in t for w in BAD)))
  if bad:await u.message.delete();return
 if t in replies:
  await u.message.reply_text(replies[t]);return
 if t=="تفعيل":
  await u.message.reply_text(f"تم التفعيل بنجاح ✅\n{VERSION}");return
 if t in("اضف رد","اضافة رد"):
  if not adm:await u.message.reply_text("للمشرفين بس ❌");return
  reply_state[user.id]=""
  await u.message.reply_text("اكتب الكلمة اللي بدك البوت يرد عليها");return
 if t=="الردود":
  await u.message.reply_text("💬 الردود:\n"+("\n".join(replies) or "ما في ردود"))
  return
 if t.startswith("حذف رد ") and adm:
  replies.pop(t[7:].strip(),None)
  await u.message.reply_text("تم حذف الرد ✅");return
 if t in("تاك","تاغ"):
   if not adm:await u.message.reply_text("للمشرفين بس ❌");return
   mem=members.get(chat.id,{})
   tags=[f'{k+1}- <a href="tg://user?id={i}">{n}</a>' for k,(i,n) in enumerate(mem.items())]
   if not tags:await u.message.reply_text("ما بعرف حدا لسا");return
   for i in range(0,len(tags),20):
    await u.message.reply_text("📣 تاك للكل\n<blockquote expandable>"+
      "\n".join(tags[i:i+20])+"</blockquote>",parse_mode="HTML")
    return
 if t=="جهاتي":
  await u.message.reply_text(f"❊ {user.first_name} ❊\n"
   f"❊ عدد جهاتك : {contacts.get(user.id,0)} ❊");return
 if t=="ج":
  x=tg(u) or user
  p=random.Random(f"{x.id}-{datetime.date.today()}").randint(1,100)
  txt=f"نسبة جمال {x.first_name} هي {p}% 😍"
  ph=await c.bot.get_user_profile_photos(x.id,limit=1)
  if ph.total_count:
   await u.message.reply_photo(ph.photos[0][-1].file_id,caption=txt)
  else:await u.message.reply_text(txt)
  return
 if t in("العاب","الالعاب","م3"):
  await u.message.reply_text("🎮 العاب\nنغزة - زواج - سورس - حظي",
   reply_markup=games_kb());return
 if t in("رسائلي","رسايلي"):
  await u.message.reply_text(f"❊ {user.first_name} ❊\n"
   f"❊ عدد رسائلك : {d['msgs']} ❊");return
 if t in("همسة","همسه"):
  x=tg(u)
  if not x:await u.message.reply_text("رد على الشخص واكتب همسة 🤫");return
  url=f"https://t.me/{c.bot.username}?start=wh_{x.id}_{chat.id}"
  await u.message.reply_text("اكتب همستك هنا 🤫",
   reply_markup=kb([[B("اكتب الهمسة 🤫",url=url)]]));return
 p=t.split()
 if len(p)==2 and p[0] in("رفع","تنزيل") and p[1] in LEVELS:
  x=tg(u)
  if not x:await u.message.reply_text("رد على الشخص اول");return
  if my<=LEVELS[p[1]]:
   await u.message.reply_text("ما بتقدر ترفع رتبة قدك او اعلى ❌");return
  if p[0]=="رفع":
   ranks[x.id]=(p[1],x.first_name)
   await u.message.reply_text(f"❊ {x.first_name} ❊\n❊ تم رفعه {p[1]} ❊")
  else:
   if rank_of(x.id)==p[1]:ranks.pop(x.id,None)
   await u.message.reply_text(f"❊ {x.first_name} ❊\n❊ تم تنزيله من {p[1]} ❊")
  return
 lists={"الادمنية":"ادمن","المدراء":"مدير","المميزين":"مميز",
  "المالكين":"مالك","المطورين":"مطور"}
 if t in lists:
  names=[n for r,n in ranks.values() if r==lists[t]]
  if lists[t]=="مطور":names.append("المطور الاساسي 👑")
  await u.message.reply_text(f"❊ {t} ❊\n"+
   ("\n".join("❊ "+n for n in names) or "ما في حدا لسا"));return
 if t=="رتبتي":
  await u.message.reply_text(f"🏅 رتبتك: {rank_of(user.id)}");return
 if t=="المطور":
  await u.message.reply_text("👑 المطور الاساسي",
   reply_markup=kb([[B("المطور 👑",url=f"tg://user?id={DEV}")]]));return
 if t in("الاوامر","اوامر"):
  await u.message.reply_text(menu());return
 if t in("عالم ايزل","عالم","العالم"):
  await u.message.reply_text("🌍 عالم ايزل",reply_markup=world_kb());return
 if t in("ايدي","id","معلوماتي"):
  await send_id(u,c,user if t=="معلوماتي" else tg(u) or user);return
 if t=="معلوماته":
  await send_id(u,c,tg(u) or user);return
 if t=="حسابي":
  await u.message.reply_text(f"{d['avatar']} {user.first_name}\n"
   f"🪙 {d['coins']} 🏆 {d['points']}");return
 if t=="م1":
  await u.message.reply_text(f"👮 الادارة {VERSION}\n"
   "بالرد: حظر فك حظر طرد كتم فك كتم تحذير\n"
   "رفع مشرف تنزيل مشرف\nرفع/تنزيل: مطور مالك مدير ادمن مميز\n"
   "تفعيل تاك اضف رد الردود المطور سورس");return
 if t=="م2":
  await u.message.reply_text(f"🛡 الحماية {VERSION}\n"
   "قفل/فتح: الروابط الصور الفيديو الملصقات التوجيه الكلمات التكرار الكل")
  return
 if t=="نرد":
  await u.message.reply_text(f"🎲 {random.randint(1,6)}");return
 if t.startswith("اذاعة ") and user.id==DEV:
  n=0
  for cid in list(chats):
   try:await c.bot.send_message(cid,t[6:]);n+=1
   except Exception:pass
  await u.message.reply_text(f"تمت الاذاعة ل {n}");return
 lm={"الروابط":"links","الصور":"photo","الفيديو":"video",
  "الملصقات":"sticker","التوجيه":"forward",
  "الكلمات":"words","التكرار":"flood"}
 if t=="قفل الكل" and adm:
  lock.update(lm.values());await u.message.reply_text("🔒 قفلت الكل");return
 if t=="فتح الكل" and adm:
  lock.clear();await u.message.reply_text("🔓 فتحت الكل");return
 for w,k in lm.items():
  if t==f"قفل {w}" and adm:
   lock.add(k);await u.message.reply_text(f"🔒 قفلت {w}");return
  if t==f"فتح {w}" and adm:
   lock.discard(k);await u.message.reply_text(f"🔓 فتحت {w}");return
 if t.startswith("ضع ترحيب ") and adm:
  welcomes[chat.id]=t[9:]
  await u.message.reply_text("✅ تم وضع الترحيب");return
 x=tg(u)
 acts=["حظر","فك حظر","طرد","كتم","فك كتم","تحذير","رفع مشرف","تنزيل مشرف"]
 if t in acts:
  if not adm:await u.message.reply_text("للمشرفين بس ❌");return
  if not x:await u.message.reply_text("رد على الشخص اول");return
  try:
   if t=="حظر":await c.bot.ban_chat_member(chat.id,x.id)
   elif t=="فك حظر":await c.bot.unban_chat_member(chat.id,x.id)
   elif t=="طرد":
    await c.bot.ban_chat_member(chat.id,x.id)
    await c.bot.unban_chat_member(chat.id,x.id)
   elif t=="كتم":
    await c.bot.restrict_chat_member(chat.id,x.id,ChatPermissions())
   elif t=="فك كتم":
    await c.bot.restrict_chat_member(chat.id,x.id,ChatPermissions(
     can_send_messages=True,can_send_photos=True,
     can_send_other_messages=True))
   elif t=="تحذير":
    k=(chat.id,x.id);warns[k]=warns.get(k,0)+1
    await u.message.reply_text(f"⚠️ تحذير {warns[k]}/3 ل {x.first_name}")
    if warns[k]>=3:await c.bot.ban_chat_member(chat.id,x.id)
    return
   elif t=="رفع مشرف":
    await c.bot.promote_chat_member(chat.id,x.id,
     can_delete_messages=True,can_restrict_members=True,
     can_invite_users=True,can_pin_messages=True)
   elif t=="تنزيل مشرف":
    await c.bot.promote_chat_member(chat.id,x.id,
     can_delete_messages=False,can_restrict_members=False,
     can_invite_users=False,can_pin_messages=False)
   await u.message.reply_text(f"✅ تم: {t} {x.first_name}")
  except Exception:
   await u.message.reply_text("ما قدرت، تأكد اني مشرف ❌")
def main():
 app=Application.builder().token(TOKEN).build()
 app.add_handler(CommandHandler("start",start))
 app.add_handler(CallbackQueryHandler(buttons))
 app.add_handler(MessageHandler(
  filters.StatusUpdate.NEW_CHAT_MEMBERS,new_member))
 app.add_handler(MessageHandler(filters.ALL,handle))
 print(VERSION+" running")
 app.run_polling(drop_pending_updates=True)
if __name__=="__main__":main()
