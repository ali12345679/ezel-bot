import os, random, time, datetime
from telegram import *
from telegram.ext import *
from telegram.constants import ChatType

TOKEN = os.getenv("TOKEN")
DEV = 998413965
OWNER = DEV
NAME = "EZEL"
CHANNEL = "https://t.me/AALlliiiiiiii"
chats = set()
locks = {}
warns = {}
welcomes = {}
users = {}
groups = {}
quiz_ans = {}
whispers = {}
pending = {}
ranks = {}
replies = {}
reply_state = {}
contacts = {}
members = {}

ADMINS = [998413965]

def save():
    pass

LEVELS = {"مميز":1,"ادمن":2,"مدير":3,"مالك":4,"مطور":5}
AVATARS = ["😎","🥷","🦁","🐺","👑","🔥","💀","🤖"]
SKINS = [("عادي","⬜",0),("ذهبي","🟨",200),("احمر","🟥",300),("ازرق","🟦",300),("اسطوري","🌈",1000)]
PHRASES = [
"ذوقك جبر خاطري 🤍","وكت المصالح تصيرون مصاحف","الدنيا ما تسوى زعل عيونك ✨","حضورك لحاله هيبة 👑","بعض الناس وجودهم عيد 🎉","القلب يعرف صاحبه 💙","مو كل غالي ينشرى 🔥","ضحكتك ترد الروح 🌹","العين ما تعلى عالحاجب 👀","اللي متلك ما بينتسى 🖤","كلام الناس ما يهز جبل ⛰️","الوفا عملة نادرة 💎","وجهك فال خير 🌙","الطيب يبقى طيب لو جار الزمن","من شافك ما عاد يشوف غيرك 😍","هيبتك تسبق اسمك 🦁","السكوت احيانا ابلغ كلام 🤫","قلبك ابيض متل الثلج ❄️","انت مو عادي، انت استثناء ⭐","الدنيا بخير طول ما انت فيها 🌍"]

def get_user(user):
    if user.id not in users:
        users[user.id] = {"coins":100,"points":0,"avatar":"😎","skin":"⬜ عادي","premium":"","gift":0,"msgs":0,"name":user.first_name}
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
            m = await c.bot.get_chat_member(u.effective_chat.id,uid)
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
    [InlineKeyboardButton("🎮 الالعاب",callback_data="games"),InlineKeyboardButton("👤 حسابي",callback_data="account")],
    [InlineKeyboardButton("😎 الافاتار",callback_data="avatar"),InlineKeyboardButton("🎨 السكن",callback_data="skin")],
    [InlineKeyboardButton("🎁 هدية يومية",callback_data="daily"),InlineKeyboardButton("🏆 الاغنياء",callback_data="top")]])

def games_kb():
    return InlineKeyboardMarkup([
    [InlineKeyboardButton("🎲 نرد",callback_data="dice"),Inline
