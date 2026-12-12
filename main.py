import os, random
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

async def admin(u, c):
    if u.effective_chat.type == ChatType.PRIVATE:
        return True
    if u.effective_user.id == DEV:
        return True
    m = await c.bot.get_chat_member(
        u.effective_chat.id, u.effective_user.id)
    return m.status in ("administrator", "creator")

def target(u):
    r = u.message.reply_to_message
    return r.from_user if r else None

async def start(u, c):
    chats.add(u.effective_chat.id)
    kb = [[InlineKeyboardButton(
        "➕ اضفني لمجموعتك",
        url=f"https://t.me/{c.bot.username}?startgroup=true")],
        [InlineKeyboardButton("📜 الاوامر",
        callback_data="cmds")]]
    await u.message.reply_text(
        f"اهلا فيك، انا {NAME} 🤖\n"
        "بوت حماية وادارة وترفيه للمجموعات\n"
        "اكتب: الاوامر",
        reply_markup=InlineKeyboardMarkup(kb))

async def buttons(u, c):
    q = u.callback_query
    await q.answer()
    if q.data == "cmds":
        await q.message.reply_text(menu())

def menu():
    return ("📜 اوامر EZEL\n\n"
    "م1 - اوامر الادارة\n"
    "م2 - اوامر الحماية\n"
    "م3 - اوامر الترفيه\n"
    "ايدي - معلوماتك\n"
    "همسة @يوزر الكلام")

async def new_member(u, c):
    for m in u.message.new_chat_members:
        txt = welcomes.get(u.effective_chat.id,
            f"نورت المجموعة {m.first_name} 🌹")
        await u.message.reply_text(txt)

async def handle(u, c):
    if not u.message or not u.effective_user:
        return
    chats.add(u.effective_chat.id)
    t = (u.message.text or "").strip()
    chat = u.effective_chat
    user = u.effective_user
    lock = locks.setdefault(chat.id, set())
    is_adm = await admin(u, c)

    if not is_adm and chat.type != ChatType.PRIVATE:
        if "links" in lock and ("http" in t or "t.me/" in t):
            await u.message.delete(); return
        if "photo" in lock and u.message.photo:
            await u.message.delete(); return
        if "sticker" in lock and u.message.sticker:
            await u.message.delete(); return
        if "forward" in lock and u.message.forward_origin:
            await u.message.delete(); return

    if t in ("الاوامر", "اوامر"):
        await u.message.reply_text(menu()); return
    if t == "م1":
        await u.message.reply_text(
        "👮 الادارة، بالرد على الشخص:\n"
        "حظر - فك حظر - طرد\n"
        "كتم - فك كتم - تحذير\n"
        "رفع مشرف - تنزيل مشرف\n"
        "ضع ترحيب + الكلام"); return
    if t == "م2":
        await u.message.reply_text(
        "🛡 الحماية:\n"
        "قفل الروابط / فتح الروابط\n"
        "قفل الصور / فتح الصور\n"
        "قفل الملصقات / فتح الملصقات\n"
        "قفل التوجيه / فتح التوجيه"); return
    if t == "م3":
        await u.message.reply_text(
        "🎮 الترفيه:\nنرد\nحجر ورقة مقص\n"
        "صراحة\nنسبة الحب\nهمسة @يوزر الكلام"); return
    if t in ("ايدي", "id"):
        await u.message.reply_text(
        f"👤 {user.first_name}\n"
        f"🆔 {user.id}\n"
        f"@{user.username or 'ما عندك يوزر'}"); return
    if t == "نرد":
        await u.message.reply_text(
            f"🎲 طلعلك: {random.randint(1,6)}"); return
    if t == "حجر ورقة مقص":
        await u.message.reply_text(random.choice(
            ["🪨 حجر", "📄 ورقة", "✂️ مقص"])); return
    if t == "صراحة":
        await u.message.reply_text(random.choice([
            "شو اكتر شي بتخاف منو؟",
            "مين اقرب شخص الك؟",
            "شو حلمك؟",
            "آخر مرة كذبت ايمت؟"])); return
    if t == "نسبة الحب":
        await u.message.reply_text(
            f"❤️ {random.randint(0,100)}%"); return
    if t.startswith("همسة "):
        await u.message.reply_text(
            "🤫 " + t[5:]); return
    if t.startswith("اذاعة ") and user.id == DEV:
        n = 0
        for cid in list(chats):
            try:
                await c.bot.send_message(cid, t[6:]); n += 1
            except Exception:
                pass
        await u.message.reply_text(f"تمت الاذاعة ل {n}"); return

    locks_map = {"الروابط":"links", "الصور":"photo",
        "الملصقات":"sticker", "التوجيه":"forward"}
    for word, key in locks_map.items():
        if t == f"قفل {word}" and is_adm:
            lock.add(key)
            await u.message.reply_text(f"🔒 تم قفل {word}")
            return
        if t == f"فتح {word}" and is_adm:
            lock.discard(key)
            await u.message.reply_text(f"🔓 تم فتح {word}")
            return

    if t.startswith("ضع ترحيب ") and is_adm:
        welcomes[chat.id] = t[9:]
        await u.message.reply_text("✅ تم وضع الترحيب"); return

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
                await c.bot.ban_chat_member(chat.id, tg.id)
            elif t == "فك حظر":
                await c.bot.unban_chat_member(chat.id, tg.id)
            elif t == "طرد":
                await c.bot.ban_chat_member(chat.id, tg.id)
                await c.bot.unban_chat_member(chat.id, tg.id)
            elif t == "كتم":
                await c.bot.restrict_chat_member(
                    chat.id, tg.id, ChatPermissions())
            elif t == "فك كتم":
                await c.bot.restrict_chat_member(chat.id, tg.id,
                    ChatPermissions(can_send_messages=True,
                    can_send_photos=True,
                    can_send_other_messages=True))
            elif t == "تحذير":
                k = (chat.id, tg.id)
                warns[k] = warns.get(k, 0) + 1
                await u.message.reply_text(
                    f"⚠️ تحذير {warns[k]}/3 ل {tg.first_name}")
                if warns[k] >= 3:
                    await c.bot.ban_chat_member(chat.id, tg.id)
                return
            elif t == "رفع مشرف":
                await c.bot.promote_chat_member(chat.id, tg.id,
                    can_delete_messages=True,
                    can_restrict_members=True,
                    can_invite_users=True,
                    can_pin_messages=True)
            elif t == "تنزيل مشرف":
                await c.bot.promote_chat_member(chat.id, tg.id,
                    can_delete_messages=False,
                    can_restrict_members=False,
                    can_invite_users=False,
                    can_pin_messages=False)
            await u.message.reply_text(f"✅ تم: {t} {tg.first_name}")
        except Exception as e:
            await u.message.reply_text(f"ما قدرت، تأكد اني مشرف ❌")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(buttons))
    app.add_handler(MessageHandler(
        filters.StatusUpdate.NEW_CHAT_MEMBERS, new_member))
    app.add_handler(MessageHandler(filters.ALL, handle))
    print("EZEL is running")
    app.run_polling(drop_pending_updates=True)

if __name__ == "__main__":
    main()
