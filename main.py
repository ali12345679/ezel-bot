import os, random, time, datetime
from telegram import *
from telegram.ext import *
from telegram.constants import ChatType

TOKEN = os.getenv("TOKEN")
DEV = 998413965
NAME = "EZEL"
CHANNEL = "https://t.me/AALlliiiiiiii"
chats = set()
locks = {}
warns = {}
welcomes = {}
users = {}
quiz_ans = {}
whispers = {}
pending = {}
ranks = {}

ADMINS = [998413965]

def save():
    pass
replies = {}
reply_state = {}
contacts = {}
members = {}
LEVELS = {"مميز":1,"ادمن":2,"مدير":3,
          "مالك":4,"مطور":5}
AVATARS = ["😎","🥷","🦁","🐺","👑","🔥","💀","🤖"]
SKINS = [("عادي","⬜",0),("ذهبي","🟨",200),
("احمر","🟥",300),("ازرق","🟦",300),
("اسطوري","🌈",1000)]
PHRASES = [
"ذوقك جبر خاطري 🤍",
"وكت المصالح تصيرون مصاحف",
"الدنيا ما تسوى زعل عيونك ✨",
"حضورك لحاله هيبة 👑",
"بعض الناس وجودهم عيد 🎉",
"القلب يعرف صاحبه 💙",
"مو كل غالي ينشرى 🔥",
"ضحكتك ترد الروح 🌹",
"العين ما تعلى عالحاجب 👀",
"اللي متلك ما بينتسى 🖤",
"كلام الناس ما يهز جبل ⛰️",
"الوفا عملة نادرة 💎",
"وجهك فال خير 🌙",
"الطيب يبقى طيب لو جار الزمن",
"من شافك ما عاد يشوف غيرك 😍",
"هيبتك تسبق اسمك 🦁",
"السكوت احيانا ابلغ كلام 🤫",
"قلبك ابيض متل الثلج ❄️",
"انت مو عادي، انت استثناء ⭐",
"الدنيا بخير طول ما انت فيها 🌍"]

def get_user(user):
    if user.id not in users:
        users[user.id] = {"coins":100,"points":0,
        "avatar":"😎","skin":"⬜ عادي","premium":"",
        "gift":0,"msgs":0,"name":user.first_name}
    users[user.id]["name"] = user.first_name
    return users[user.id]

def rank_of(uid):
    if uid == DEV:
        return "المطور الاساسي"
    return ranks.get(uid,("عضو",""))[0]

async def level(u,c):
    uid = u.effective_user.id
    lv = LEVELS.get(rank_of(uid),0)
    if uid == DEV:
        lv = 5
    if u.effective_chat.type != ChatType.PRIVATE:
        try:
            m = await c.bot.get_chat_member(
                u.effective_chat.id,uid)
            if m.status == "creator":
                lv = max(lv,4)
            elif m.status == "administrator":
                lv = max(lv,3)
        except Exception:
            pass
    return lv

def target(u):
    r = u.message.reply_to_message
    return r.from_user if r else u.effective_user

def menu():
    return ("📜 اوامر EZEL\n\n"
    "🌍 عالم ايزل - 🎮 العاب\n"
    "🆔 ايدي - 💬 رسائلي - 📇 جهاتي\n"
    "ج نسبة الجمال - 🤫 همسة بالرد\n"
    "تفعيل - تاك - اضف رد - الردود\n"
    "م1 ادارة - م2 حماية - م3 ترفيه")

def world_kb():
    return InlineKeyboardMarkup([
    [InlineKeyboardButton("🎮 الالعاب",callback_data="games"),
     InlineKeyboardButton("👤 حسابي",callback_data="account")],
    [InlineKeyboardButton("😎 الافاتار",callback_data="avatar"),
     InlineKeyboardButton("🎨 السكن",callback_data="skin")],
    [InlineKeyboardButton("🎁 هدية يومية",callback_data="daily"),
     InlineKeyboardButton("🏆 الاغنياء",callback_data="top")]])

def games_kb():
    return InlineKeyboardMarkup([
    [InlineKeyboardButton("🎲 نرد",callback_data="dice"),
     InlineKeyboardButton("🏁 سباق",callback_data="race")],
    [InlineKeyboardButton("🎨 حرب الالوان",callback_data="color"),
     InlineKeyboardButton("❓ اسئلة",callback_data="quiz")],
    [InlineKeyboardButton("♟️ شطرنج",callback_data="chess"),
     InlineKeyboardButton("✂️ حجر ورقة",callback_data="rps")],
    [InlineKeyboardButton("🔙 رجوع",callback_data="world")]])

def account_text(user):
    d = get_user(user)
    return (f"{d['avatar']} {user.first_name}\n"
    f"🏅 الرتبة: {rank_of(user.id)}\n"
    f"🎨 السكن: {d['skin']}\n"
    f"🪙 عملات: {d['coins']}\n"
    f"🏆 نقاط: {d['points']}\n"
    f"💬 رسائله: {d.get('msgs',0)}\n🆔 {user.id}")


def created(uid):
    D = datetime.date
    anchors = [
    (10000000,D(2013,9,1)),(50000000,D(2014,6,1)),
    (100000000,D(2015,2,1)),(200000000,D(2016,7,1)),
    (300000000,D(2017,4,1)),(500000000,D(2018,8,1)),
    (700000000,D(2019,5,1)),(900000000,D(2020,1,1)),
    (998413965,D(2020,3,10)),(1200000000,D(2020,9,1)),
    (1500000000,D(2021,6,1)),(1800000000,D(2022,2,1)),
    (5000000000,D(2022,8,1)),(6000000000,D(2023,6,1)),
    (7000000000,D(2024,3,1)),(8000000000,D(2025,1,1)),
    (9000000000,D(2026,1,1))]
    for (i1,d1),(i2,d2) in zip(anchors,anchors[1:]):
        if i1 <= uid <= i2:
            ratio = (uid-i1)/(i2-i1)
            days = (d2-d1).days * ratio
            date = d1 + datetime.timedelta(days=days)
            return date.isoformat() + " ~"
    return anchors[-1][1].isoformat() + " ~"

async def send_id(u,c,user):
    d = get_user(user)
    bio = ""
    try:
        info = await c.bot.get_chat(user.id)
        bio = info.bio or ""
    except Exception:
        pass
    photos = await c.bot.get_user_profile_photos(
        user.id,limit=1)
    top, bottom = random.sample(PHRASES,2)
    cap = (top + "\n"
      f"• NAME ↪ {user.first_name}\n"
      f"• ID ↪ {user.id}\n"
      f"• USE ↪ @{user.username or 'لا يوجد'}\n"
      f"• STA ↪ {rank_of(user.id)}\n"
      f"• CR ↪ {created(user.id)}\n"
      f"• MSG ↪ {d.get('msgs',0)}\n"
      f"• Photos ↪ {photos.total_count}\n"
      + bottom)
    if bio:
        cap += "\n" + bio
    kb = InlineKeyboardMarkup([
      [InlineKeyboardButton(user.first_name,
        url=f"tg://user?id={user.id}")],
      [InlineKeyboardButton("قناتي 📢",url=CHANNEL)]])
    if photos.total_count:
        await u.message.reply_photo(
          photos.photos[0][-1].file_id,
          caption=cap,reply_markup=kb)
    else:
        await u.message.reply_text(cap,reply_markup=kb)

async def cb(u,c):
    q = u.callback_query
    await q.answer()
    user = q.from_user
    d = get_user(user)
    data = q.data
    if data == "world":
        await q.edit_message_text(
        "🌍 عالم ايزل",reply_markup=world_kb())
    elif data == "games":
        await q.edit_message_text(
        "🎮 اختار لعبة",reply_markup=games_kb())
    elif data == "account":
        await q.edit_message_text(
        account_text(user),reply_markup=world_kb())
    elif data == "avatar":
        d["avatar"] = random.choice(AVATARS)
        save()
        await q.edit_message_text(
        f"صار افاتارك {d['avatar']}",
        reply_markup=world_kb())
    elif data == "skin":
        d["skin"] = random.choice(SKINS)
        save()
        await q.edit_message_text(
        f"صار سكنك {d['skin']}",
        reply_markup=world_kb())
    elif data == "daily":
        today = str(datetime.date.today())
        if d.get("daily") == today:
            txt = "🎁 اخدت هديتك اليوم، ارجع بكرا"
        else:
            d["daily"] = today
            d["coins"] += 100
            save()
            txt = "🎁 +100 عملة، صار معك " + str(d["coins"])
        await q.edit_message_text(txt,reply_markup=world_kb())
    elif data == "top":
        rows = sorted(DB["users"].values(),
        key=lambda x:-x.get("coins",0))[:10]
        txt = "🏆 الاغنياء\n" + "\n".join(
        f"{i+1}. {x['name']} 🪙 {x['coins']}"
        for i,x in enumerate(rows))
        await q.edit_message_text(txt,reply_markup=world_kb())
    elif data in ("dice","race","color",
                  "quiz","chess","rps"):
        win = random.choice([True,False])
        if win:
            d["coins"] += 20
            d["points"] += 10
            txt = "🏆 فزت! +20 عملة +10 نقاط"
        else:
            txt = "😅 خسرت هالمرة، جرب مرة تانية"
        save()
        await q.edit_message_text(txt,reply_markup=games_kb())

async def start(u,c):
    get_user(u.effective_user)
    await u.message.reply_text(
    "اهلا فيك ببوت EZEL 🤖\nاكتب اوامر",
    reply_markup=world_kb())

async def on_text(u,c):
    msg = u.message
    user = u.effective_user
    chat = u.effective_chat
    d = get_user(user)
    d["msgs"] = d.get("msgs",0) + 1
    save()
    t = (msg.text or "").strip()
    low = t.lower()
    gid = str(chat.id)
    is_admin = user.id in ADMINS

    if low in ("اوامر","الاوامر","/menu"):
        await msg.reply_text(menu())
    elif low in ("عالم ايزل","العالم","عالم"):
        await msg.reply_text("🌍 عالم ايزل",
        reply_markup=world_kb())
    elif low in ("العاب","الالعاب"):
        await msg.reply_text("🎮 اختار لعبة",
        reply_markup=games_kb())
    elif low in ("ايدي","id"):
        await send_id(u,c,target(u))
    elif low == "رسائلي":
        await msg.reply_text(
        f"💬 رسائلك: {d.get('msgs',0)}")
    elif low == "جهاتي":
        await msg.reply_text(f"📇 جهاتك: {d.get('contacts',0)}")
    elif low == "ج":
        who = target(u)
        await msg.reply_text(
        f"✨ جمال {who.first_name}: "
        f"{random.randint(50,100)}%")
    elif low.startswith("همسة") and msg.reply_to_message:
        who = msg.reply_to_message.from_user
        secret = t[4:].strip() or "🤫"
        kb = InlineKeyboardMarkup([[
        InlineKeyboardButton("👀 شوف الهمسة",
        callback_data=f"whisper:{who.id}:{secret}")]])
        await msg.reply_text(
        f"🤫 همسة لـ {who.first_name}",
        reply_markup=kb)
    elif low == "م1":
        await msg.reply_text(
        "🛡️ م1 ادارة:\nرفع ادمن - تنزيل ادمن\n"
        "كتم - الغاء كتم - حظر - طرد")
    elif low == "م2":
        await msg.reply_text(
        "🔒 م2 حماية:\nقفل الروابط - فتح الروابط\n"
        "قفل الصور - فتح الصور")
    elif low == "م3":
        await msg.reply_text(
        "🎉 م3 ترفيه:\nج - همسة - العاب - عالم ايزل")
    elif low == "تفعيل":
        DB["groups"][gid] = True
        save()
        await msg.reply_text("✅ تم تفعيل البوت هون")
    elif low == "تاك" and is_admin:
        await msg.reply_text("@all 📣 انتبهوا يا جماعة")

    elif low.startswith("اضف رد") and is_admin:
        body = t[6:].strip()
        if "=" in body:
            k,v = [x.strip() for x in body.split("=",1)]
            DB["replies"].setdefault(gid,{})[k] = v
            save()
            await msg.reply_text(f"✅ انضاف رد: {k}")
        else:
            await msg.reply_text("اكتب: اضف رد كلمة = الجواب")
    elif low == "الردود":
        r = DB["replies"].get(gid,{})
        await msg.reply_text(
        "💬 الردود:\n" + ("\n".join(r) or "ما في ردود"))
    elif low.startswith("حذف رد") and is_admin:
        k = t[6:].strip()
        DB["replies"].get(gid,{}).pop(k,None)
        save()
        await msg.reply_text(f"🗑️ انحذف: {k}")
    elif low in ("رفع ادمن","تنزيل ادمن") and is_admin:
        who = target(u)
        if low == "رفع ادمن":
            if who.id not in ADMINS:
                ADMINS.append(who.id)
            txt = f"⬆️ صار ادمن: {who.first_name}"
        else:
            if who.id in ADMINS and who.id != OWNER:
                ADMINS.remove(who.id)
            txt = f"⬇️ نزل من الادمن: {who.first_name}"
        await msg.reply_text(txt)
    elif low in ("كتم","الغاء كتم","حظر","طرد") and is_admin:
        who = target(u)
        try:
            if low == "كتم":
                await c.bot.restrict_chat_member(
                chat.id,who.id,permissions=
                ChatPermissions(can_send_messages=False))
            elif low == "الغاء كتم":
                await c.bot.restrict_chat_member(
                chat.id,who.id,permissions=
                ChatPermissions(can_send_messages=True,
                can_send_other_messages=True,
                can_add_web_page_previews=True))
            elif low == "حظر":
                await c.bot.ban_chat_member(chat.id,who.id)
            else:
                await c.bot.ban_chat_member(chat.id,who.id)
                await c.bot.unban_chat_member(chat.id,who.id)
            await msg.reply_text(f"✅ {low}: {who.first_name}")
        except Exception as e:
            await msg.reply_text(f"ما قدرت: {e}")
    elif low in ("قفل الروابط","فتح الروابط",
                 "قفل الصور","فتح الصور") and is_admin:
        DB["locks"].setdefault(gid,{})[low] = low.startswith("قفل")
        save()
        await msg.reply_text(f"🔒 {low} تم")
    elif t in DB["replies"].get(gid,{}):
        await msg.reply_text(DB["replies"][gid][t])

async def whisper_cb(u,c):
    q = u.callback_query
    parts = q.data.split(":",2)
    if str(q.from_user.id) != parts[1]:
        await q.answer("مو الك هالهمسة 🤫",show_alert=True)
        return
    await q.answer(parts[2],show_alert=True)

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start",start))
    app.add_handler(CallbackQueryHandler(
        whisper_cb,pattern="^whisper:"))
    app.add_handler(CallbackQueryHandler(cb))
    app.add_handler(MessageHandler(
        filters.TEXT & ~filters.COMMAND,on_text))
    print("EZEL bot running...")
    app.run_polling()

if __name__ == "__main__":
    main()
