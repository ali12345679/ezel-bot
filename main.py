import os, random, time
from telegram import *
from telegram.ext import *
from telegram.constants import ChatType

TOKEN = os.getenv("TOKEN")
DEV = 998413965
NAME = "EZEL"
chats = set()
locks = {}
warns = {}
welcomes = {}
users = {}
quiz_ans = {}
whispers = {}
pending = {}
ranks = {}
LEVELS = {"مميز":1,"ادمن":2,"مدير":3,
          "مالك":4,"مطور":5}
AVATARS = ["😎","🥷","🦁","🐺","👑","🔥","💀","🤖"]
SKINS = [("عادي","⬜",0),("ذهبي","🟨",200),
("احمر","🟥",300),("ازرق","🟦",300),
("اسطوري","🌈",1000)]

def get_user(user):
    if user.id not in users:
        users[user.id] = {"coins":100,"points":0,
        "avatar":"😎","skin":"⬜ عادي","premium":"",
        "gift":0,"name":user.first_name}
    users[user.id]["name"] = user.first_name
    return users[user.id]

def rank_of(uid):
    if uid == DEV:
        return "مطور"
    return ranks.get(uid,("عضو",""))[0]

async def level(u,c):
    uid = u.effective_user.id
    lv = LEVELS.get(rank_of(uid),0)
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

async def admin(u,c):
    if u.effective_chat.type == ChatType.PRIVATE:
        return True
    return await level(u,c) >= 2

def target(u):
    r = u.message.reply_to_message
    return r.from_user if r else None

def menu():
    return ("📜 اوامر EZEL\n\n"
    "🌍 عالم ايزل\n🆔 ايدي\n🎁 هدية\n"
    "🤫 همسة (بالرد على الشخص)\n"
    "م1 ادارة - م2 حماية - م3 ترفيه\n"
    "يوزر مميز + الاسم (500 عملة)")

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
    f"⭐ يوزر مميز: {d['premium'] or 'ما عندك'}\n"
    f"🪙 عملات: {d['coins']}\n"
    f"🏆 نقاط: {d['points']}\n🆔 {user.id}")

async def start(u,c):
    chats.add(u.effective_chat.id)
    get_user(u.effective_user)
    if c.args and c.args[0].startswith("wh_"):
        try:
            _,tid,cid = c.args[0].split("_")
            pending[u.effective_user.id] = (int(tid),int(cid))
            await u.message.reply_text("اكتب همستك هنا 🤫")
            return
        except Exception:
            pass
    kb = [[InlineKeyboardButton("➕ اضفني لمجموعتك",
      url=f"https://t.me/{c.bot.username}?startgroup=true")],
      [InlineKeyboardButton("🌍 عالم ايزل",callback_data="world")]]
    await u.message.reply_text(
      f"اهلا فيك بعالم {NAME} 🌍\nاكتب: عالم ايزل",
      reply_markup=InlineKeyboardMarkup(kb))

async def buttons(u,c):
    q = u.callback_query
    if q.data.startswith("wh_"):
        w = whispers.get(q.data[3:])
        if not w:
            await q.answer("انتهت الهمسة",show_alert=True)
            return
        if q.from_user.id in (w[0],w[1]):
            await q.answer(w[2],show_alert=True)
        else:
            await q.answer("هذه الهمسة ليست لك 😡",show_alert=True)
        return
    await q.answer()
    user = q.from_user
    d = get_user(user)
    data = q.data
    if data == "world":
        await q.message.reply_text("🌍 عالم ايزل",
            reply_markup=world_kb())
    elif data == "games":
        await q.message.reply_text("🎮 اختار لعبة",
            reply_markup=games_kb())
    elif data == "account":
        await q.message.reply_text(account_text(user))
    elif data == "top":
        top = sorted(users.values(),
            key=lambda x:x["coins"],reverse=True)[:10]
        txt = "🏆 الاغنياء\n" + "\n".join(
            f"{x['avatar']} {x['name']}: {x['coins']}🪙"
            for x in top)
        await q.message.reply_text(txt or "فاضي")
    elif data == "daily":
        now = time.time()
        if now - d["gift"] < 86400:
            await q.message.reply_text("اخدت هديتك اليوم 🎁")
        else:
            d["gift"] = now
            amt = random.randint(50,200)
            d["coins"] += amt
            await q.message.reply_text(f"🎁 ربحت {amt} عملة")
    elif data == "avatar":
        kb = [[InlineKeyboardButton(a,callback_data=f"av_{i}")]
              for i,a in enumerate(AVATARS)]
        await q.message.reply_text("اختار افاتارك 😎",
            reply_markup=InlineKeyboardMarkup(kb))
    elif data.startswith("av_"):
        d["avatar"] = AVATARS[int(data[3:])]
        await q.message.reply_text(
            f"صار افاتارك {d['avatar']} ✅")
    elif data == "skin":
        kb = [[InlineKeyboardButton(
            f"{e} {n} - {p}🪙",callback_data=f"sk_{i}")]
            for i,(n,e,p) in enumerate(SKINS)]
        await q.message.reply_text("اختار سكنك 🎨",
            reply_markup=InlineKeyboardMarkup(kb))
    elif data.startswith("sk_"):
        n,e,p = SKINS[int(data[3:])]
        if d["coins"] < p:
            await q.message.reply_text("عملاتك ما بتكفي ❌")
        else:
            d["coins"] -= p
            d["skin"] = f"{e} {n}"
            await q.message.reply_text(f"صار سكنك {e} {n} ✅")
    elif data == "dice":
        n = random.randint(1,6)
        win = n*10
        d["coins"] += win; d["points"] += n
        await q.message.reply_text(f"🎲 طلعلك {n} وربحت {win}🪙")
    elif data == "race":
        a,b = random.randint(1,6),random.randint(1,6)
        if a > b:
            d["coins"] += 50; d["points"] += 10
            txt = f"🏁 انت {a} - البوت {b}\nربحت 50🪙"
        elif a < b:
            txt = f"🏁 انت {a} - البوت {b}\nخسرت 😅"
        else:
            txt = f"🏁 تعادل {a} - {b}"
        await q.message.reply_text(txt)
    elif data == "rps":
        await q.message.reply_text("اختار:",
          reply_markup=InlineKeyboardMarkup([[
          InlineKeyboardButton("🪨",callback_data="rps_0"),
          InlineKeyboardButton("📄",callback_data="rps_1"),
          InlineKeyboardButton("✂️",callback_data="rps_2")]]))
    elif data.startswith("rps_"):
        me = int(data[4:]); bot = random.randint(0,2)
        names = ["🪨 حجر","📄 ورقة","✂️ مقص"]
        if me == bot:
            txt = "تعادل"
        elif (me-bot) % 3 == 1:
            d["coins"] += 30; txt = "ربحت 30🪙"
        else:
            txt = "خسرت"
        await q.message.reply_text(
          f"انت {names[me]} - البوت {names[bot]}\n{txt}")
    elif data == "color":
        await q.message.reply_text("🎨 اختار لونك:",
          reply_markup=InlineKeyboardMarkup([[
          InlineKeyboardButton("🔴",callback_data="col_0"),
          InlineKeyboardButton("🔵",callback_data="col_1"),
          InlineKeyboardButton("🟢",callback_data="col_2"),
          InlineKeyboardButton("🟡",callback_data="col_3")]]))
    elif data.startswith("col_"):
        me = int(data[4:]); bot = random.randint(0,3)
        cols = ["🔴","🔵","🟢","🟡"]
        if me == bot:
            d["coins"] += 80; d["points"] += 15
            txt = "نفس اللون، ربحت 80🪙 🔥"
        else:
            txt = "مو نفس اللون 😅"
        await q.message.reply_text(
          f"انت {cols[me]} - البوت {cols[bot]}\n{txt}")
    elif data == "quiz":
        qs = [("عاصمة سوريا؟",["حلب","دمشق","حمص"],1),
              ("2+2؟",["3","4","5"],1),
              ("اكبر كوكب؟",["الارض","المريخ","المشتري"],2)]
        question,opts,ans = random.choice(qs)
        quiz_ans[user.id] = ans
        kb = [[InlineKeyboardButton(o,
            callback_data=f"qz_{i}")] for i,o in enumerate(opts)]
        await q.message.reply_text("❓ "+question,
            reply_markup=InlineKeyboardMarkup(kb))
    elif data.startswith("qz_"):
        if int(data[3:]) == quiz_ans.get(user.id,-1):
            d["coins"] += 40; d["points"] += 10
            await q.message.reply_text("صح ✅ ربحت 40🪙")
        else:
            await q.message.reply_text("غلط ❌")
    elif data == "chess":
        await q.message.reply_text(
          "♟️ لغز شطرنج: الملك محاصر، "
          "شو اقوى قطعة للكش مات؟",
          reply_markup=InlineKeyboardMarkup([[
          InlineKeyboardButton("الوزير",callback_data="ch_0"),
          InlineKeyboardButton("الجندي",callback_data="ch_1")]]))
    elif data.startswith("ch_"):
        if data == "ch_0":
            d["coins"] += 40
            await q.message.reply_text("صح ♟️ ربحت 40🪙")
        else:
            await q.message.reply_text("غلط، الوزير اقوى ❌")

async def new_member(u,c):
    for m in u.message.new_chat_members:
        txt = welcomes.get(u.effective_chat.id,
            f"نورت المجموعة {m.first_name} 🌹")
        await u.message.reply_text(txt)

async def handle(u,c):
    if not u.message or not u.effective_user:
        return
    chats.add(u.effective_chat.id)
    t = (u.message.text or "").strip()
    chat = u.effective_chat
    user = u.effective_user
    d = get_user(user)
    if chat.type == ChatType.PRIVATE and user.id in pending and t:
        tid,cid = pending.pop(user.id)
        wid = str(random.randint(100000,999999999))
        whispers[wid] = (user.id,tid,t)
        await c.bot.send_message(cid,
            "🤫 همسة سرية\nاضغط الزر لقراءتها",
            reply_markup=InlineKeyboardMarkup([[
            InlineKeyboardButton("قراءة الهمسة 🤫",
                callback_data="wh_"+wid)]]))
        await u.message.reply_text("تم ارسال الهمسة ✅")
        return
    lock = locks.setdefault(chat.id,set())
    my_lv = await level(u,c)
    is_adm = my_lv >= 2 or chat.type == ChatType.PRIVATE
    if not is_adm and chat.type != ChatType.PRIVATE:
        if "links" in lock and ("http" in t or "t.me/" in t):
            await u.message.delete(); return
        if "photo" in lock and u.message.photo:
            await u.message.delete(); return
        if "sticker" in lock and u.message.sticker:
            await u.message.delete(); return
        if "forward" in lock and u.message.forward_origin:
            await u.message.delete(); return
    if t in ("همسة","همسه"):
        tg = target(u)
        if not tg:
            await u.message.reply_text(
                "رد على الشخص واكتب همسة 🤫")
            return
        url = (f"https://t.me/{c.bot.username}"
               f"?start=wh_{tg.id}_{chat.id}")
        await u.message.reply_text("اكتب همستك هنا 🤫",
            reply_markup=InlineKeyboardMarkup([[
            InlineKeyboardButton("اكتب الهمسة 🤫",url=url)]]))
        return
    parts = t.split()
    if len(parts) == 2 and parts[0] in ("رفع","تنزيل") \
       and parts[1] in LEVELS:
        rank = parts[1]
        tg = target(u)
        if not tg:
            await u.message.reply_text("رد على الشخص اول")
            return
        if my_lv <= LEVELS[rank]:
            await u.message.reply_text(
                "ما بتقدر ترفع رتبة قدك او اعلى منك ❌")
            return
        if parts[0] == "رفع":
            ranks[tg.id] = (rank,tg.first_name)
            await u.message.reply_text(
                f"❊ المستخدم ذا : {tg.first_name} ❊\n"
                f"❊ تم رفعه {rank} ❊")
        else:
            if rank_of(tg.id) == rank:
                ranks.pop(tg.id,None)
            await u.message.reply_text(
                f"❊ المستخدم ذا : {tg.first_name} ❊\n"
                f"❊ تم تنزيله من {rank} ❊")
        return
    lists = {"الادمنية":"ادمن","المدراء":"مدير",
      "المميزين":"مميز","المالكين":"مالك",
      "المطورين":"مطور"}
    if t in lists:
        rank = lists[t]
        names = [n for r,n in ranks.values() if r == rank]
        if rank == "مطور":
            names.append("المطور الاساسي 👑")
        await u.message.reply_text(
            f"❊ {t} ❊\n" +
            ("\n".join(f"❊ {n}" for n in names)
             or "ما في حدا لسا"))
        return
    if t == "رتبتي":
        await u.message.reply_text(
            f"🏅 رتبتك: {rank_of(user.id)}")
        return
    if t in ("الاوامر","اوامر"):
        await u.message.reply_text(menu()); return
    if t in ("عالم ايزل","عالم","العالم"):
        await u.message.reply_text("🌍 عالم ايزل",
            reply_markup=world_kb()); return
    if t in ("ايدي","id","حسابي"):
        cap = account_text(user)
        photos = await c.bot.get_user_profile_photos(
            user.id,limit=1)
        if photos.total_count:
            await u.message.reply_photo(
              photos.photos[0][-1].file_id,caption=cap)
        else:
            await u.message.reply_text(cap)
        return
    if t == "هدية":
        await u.message.reply_text("اكبس عالم ايزل 🎁",
            reply_markup=world_kb()); return
    if t.startswith("يوزر مميز "):
        name = t[10:].strip()
        taken = any(x["premium"] == name
                    for x in users.values())
        if taken:
            await u.message.reply_text("هاليوزر مأخوذ ❌")
        elif d["coins"] < 500:
            await u.message.reply_text(
              f"بدك 500🪙، معك {d['coins']}")
        else:
            d["coins"] -= 500; d["premium"] = name
            await u.message.reply_text(
              f"صار يوزرك المميز ⭐ {name}")
        return
    if t == "م1":
        await u.message.reply_text(
        "👮 بالرد: حظر فك حظر طرد كتم فك كتم\n"
        "تحذير رفع مشرف تنزيل مشرف\n"
        "🏅 رفع/تنزيل: مطور مالك مدير ادمن مميز\n"
        "الادمنية - المدراء - المميزين - رتبتي\n"
        "ضع ترحيب + الكلام")
        return
    if t == "م2":
        await u.message.reply_text(
        "🛡 قفل/فتح: الروابط الصور الملصقات التوجيه")
        return
    if t == "م3":
        await u.message.reply_text("🎮 اكتب: عالم ايزل",
            reply_markup=games_kb()); return
    if t == "نرد":
        await u.message.reply_text(
            f"🎲 {random.randint(1,6)}"); return
    if t == "صراحة":
        await u.message.reply_text(random.choice([
          "شو اكتر شي بتخاف منو؟","مين اقرب شخص الك؟",
          "شو حلمك؟"])); return
    if t.startswith("اذاعة ") and user.id == DEV:
        n = 0
        for cid in list(chats):
            try:
                await c.bot.send_message(cid,t[6:]); n += 1
            except Exception:
                pass
        await u.message.reply_text(f"تمت الاذاعة ل {n}")
        return
    locks_map = {"الروابط":"links","الصور":"photo",
      "الملصقات":"sticker","التوجيه":"forward"}
    for word,key in locks_map.items():
        if t == f"قفل {word}" and is_adm:
            lock.add(key)
            await u.message.reply_text(f"🔒 قفلت {word}")
            return
        if t == f"فتح {word}" and is_adm:
            lock.discard(key)
            await u.message.reply_text(f"🔓 فتحت {word}")
            return
    if t.startswith("ضع ترحيب ") and is_adm:
        welcomes[chat.id] = t[9:]
        await u.message.reply_text("✅ تم وضع الترحيب")
        return
    tg = target(u)
    actions = ["حظر","فك حظر","طرد","كتم","فك كتم",
      "تحذير","رفع مشرف","تنزيل مشرف"]
    if t in actions:
        if not is_adm:
            await u.message.reply_text("للمشرفين بس ❌"); return
        if not tg:
            await u.message.reply_text("رد على الشخص اول"); return
        try:
            if t == "حظر":
                await c.bot.ban_chat_member(chat.id,tg.id)
            elif t == "فك حظر":
                await c.bot.unban_chat_member(chat.id,tg.id)
            elif t == "طرد":
                await c.bot.ban_chat_member(chat.id,tg.id)
                await c.bot.unban_chat_member(chat.id,tg.id)
            elif t == "كتم":
                await c.bot.restrict_chat_member(
                    chat.id,tg.id,ChatPermissions())
            elif t == "فك كتم":
                await c.bot.restrict_chat_member(chat.id,tg.id,
                  ChatPermissions(can_send_messages=True,
                  can_send_photos=True,
                  can_send_other_messages=True))
            elif t == "تحذير":
                k = (chat.id,tg.id)
                warns[k] = warns.get(k,0)+1
                await u.message.reply_text(
                  f"⚠️ تحذير {warns[k]}/3 ل {tg.first_name}")
                if warns[k] >= 3:
                    await c.bot.ban_chat_member(chat.id,tg.id)
                return
            elif t == "رفع مشرف":
                await c.bot.promote_chat_member(chat.id,tg.id,
                  can_delete_messages=True,
                  can_restrict_members=True,
                  can_invite_users=True,can_pin_messages=True)
            elif t == "تنزيل مشرف":
                await c.bot.promote_chat_member(chat.id,tg.id,
                  can_delete_messages=False,
                  can_restrict_members=False,
                  can_invite_users=False,can_pin_messages=False)
            await u.message.reply_text(
                f"✅ تم: {t} {tg.first_name}")
        except Exception:
            await u.message.reply_text(
                "ما قدرت، تأكد اني مشرف ❌")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start",start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_handler(MessageHandler(
      filters.StatusUpdate.NEW_CHAT_MEMBERS,new_member))
    app.add_handler(MessageHandler(filters.ALL,handle))
    print("EZEL V3 running")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
