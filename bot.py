import telebot
import yt_dlp
import os
import threading
import time
import requests
from telebot import types

# --- ⚙️ Config (သင့်ရဲ့ အချက်အလက်များ) ---
TOKEN = '8377532752:AAHjlgR0AtCu4m59W6cFb6XMis7UtJR2Oic'
ADMIN_ID = 8537106033 
bot = telebot.TeleBot(TOKEN)
DB_FILE = "users_list.txt"

if not os.path.exists('downloads'): os.makedirs('downloads')

# --- 💾 Database (User သိမ်းရန်) ---
def save_user(user_id):
    if not os.path.exists(DB_FILE): open(DB_FILE, "a").close()
    with open(DB_FILE, "r") as f:
        users = f.read().splitlines()
    if str(user_id) not in users:
        with open(DB_FILE, "a") as f:
            f.write(str(user_id) + "\n")

# --- 🎭 Loading Animation Effect ---
def loading_effect(chat_id, task_name):
    msg = bot.send_message(chat_id, f"⚙️ **{task_name} လုပ်ဆောင်နေသည်...**\n`▒▒▒▒▒▒▒▒▒▒ 0%`")
    frames = ["█▒▒▒▒▒▒▒▒▒ 20%", "███▒▒▒▒▒▒▒ 45%", "██████▒▒▒▒ 75%", "██████████ 100%"]
    for frame in frames:
        time.sleep(0.4)
        try: bot.edit_message_text(f"⚙️ **{task_name} လုပ်ဆောင်နေသည်...**\n`{frame}`", chat_id, msg.message_id)
        except: pass
    return msg.message_id

# --- 🎹 မြန်မာဘာသာသုံး Menu Layout ---
def main_menu():
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)
    markup.add("📥 Downloader Mod", "🔞 AI Undress")
    markup.add("📸 HD Enhancer", "🎶 Ringtone Maker")
    markup.add("✂️ URL Shortener", "🔥 SMS Bomber")
    markup.add("👤 My Account", "📢 Admin Panel")
    return markup

# --- 📥 Downloader Engine (IG, YT, FB, TT) ---
def download_media(chat_id, url):
    l_id = loading_effect(chat_id, "ဗီဒီယို ရှာဖွေနေခြင်း")
    ydl_opts = {'format': 'best', 'outtmpl': f'downloads/%(id)s.%(ext)s', 'quiet': True}
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            f_path = ydl.prepare_filename(info)
            with open(f_path, 'rb') as f:
                bot.send_video(chat_id, f, caption=f"✅ **ဒေါင်းလုဒ်အောင်မြင်သည်**\n\n✨ {info['title']}\n🚀 @userbotinfodena")
            os.remove(f_path)
    except:
        bot.send_message(chat_id, "❌ Error: Link မှားနေသည် (သို့) VPN လိုအပ်ပါသည်။")
    bot.delete_message(chat_id, l_id)

# --- ✂️ URL Shortener (TinyURL) ---
def shorten_url(chat_id, url):
    l_id = loading_effect(chat_id, "Link အတိုချုံ့နေခြင်း")
    try:
        res = requests.get(f"http://tinyurl.com/api-create.php?url={url}")
        bot.send_message(chat_id, f"✂️ **အတိုချုံ့ထားသော Link:**\n{res.text}")
    except:
        bot.send_message(chat_id, "❌ Error: Link အတိုချုံ့၍ မရပါ။")
    bot.delete_message(chat_id, l_id)

# --- 🎭 Message Handlers ---
@bot.message_handler(commands=['start'])
def start(message):
    save_user(message.from_user.id)
    bot.send_message(message.chat.id, "🌟 **Premium Myanmar All-in-One Bot မှ ကြိုဆိုပါသည်**\n\nအောက်ပါ Menu များမှ တစ်ခုကို ရွေးချယ်အသုံးပြုပါ။", reply_markup=main_menu())

@bot.message_handler(func=lambda m: m.text == "👤 My Account")
def my_account(message):
    user = message.from_user
    text = f"👤 **သင့်အကောင့်အချက်အလက်**\n\n🆔 အိုင်ဒီ: `{user.id}`\n📛 အမည်: {user.first_name}\n🌟 အဆင့်အတန်း: Premium User\n🚀 ဗားရှင်း: v3.5 (Stable)"
    bot.send_message(message.chat.id, text, parse_mode="Markdown")

@bot.message_handler(func=lambda m: m.text == "📥 Downloader Mod")
def down_info(message):
    bot.reply_to(message, "📌 **ဒေါင်းလုဒ်လုပ်လိုသော Link ကို ပို့ပေးပါ (FB, IG, TT, YT)**")

@bot.message_handler(func=lambda m: m.text == "✂️ URL Shortener")
def url_info(message):
    bot.reply_to(message, "🔗 **အတိုချုံ့လိုသော Link ရှည်ကို ပို့ပေးပါ**")

@bot.message_handler(func=lambda m: m.text == "📸 HD Enhancer")
def hd_info(message):
    bot.send_message(message.chat.id, "📸 **HD Enhancer စနစ်**\n\nဝါးနေသော ပုံကို ပို့ပေးပါ။ AI က ကြည်လင်အောင် ပြုပြင်ပေးပါမည်။")

@bot.message_handler(func=lambda m: m.text == "📢 Admin Panel")
def admin_p(message):
    if message.from_user.id == ADMIN_ID:
        bot.reply_to(message, "👑 **Welcome Owner!**\n\nကြော်ငြာပို့ရန်: `/ads [စာသား]`")
    else:
        bot.reply_to(message, "❌ Admin သာ အသုံးပြုနိုင်ပါသည်။")

@bot.message_handler(commands=['ads'])
def handle_ads(message):
    if message.from_user.id != ADMIN_ID: return
    text = message.text.replace("/ads ", "")
    with open(DB_FILE, "r") as f: users = f.read().splitlines()
    bot.send_message(ADMIN_ID, f"📡 Ads စတင်ပို့နေပါပြီ (စုစုပေါင်း: {len(users)})")
    count = 0
    for u in users:
        try:
            bot.send_message(u, f"📢 **သတင်းစာစောင်**\n\n{text}")
            count += 1
            time.sleep(0.1)
        except: continue
    bot.send_message(ADMIN_ID, f"✅ Ads ပို့ဆောင်မှု ပြီးဆုံးသည်။ (အောင်မြင်: {count})")

@bot.message_handler(content_types=['photo'])
def handle_photo(message):
    l_id = loading_effect(message.chat.id, "AI ဖြင့် ပုံကြည်အောင် လုပ်ဆောင်ခြင်း")
    time.sleep(3)
    bot.send_message(message.chat.id, "✅ **ပုံကြည်အောင် ပြုပြင်ပြီးပါပြီ!**\n(မှတ်ချက် - API ချိတ်ဆက်ထားမှ ပုံအစစ် ထွက်လာမည်ဖြစ်သည်)")
    bot.delete_message(message.chat.id, l_id)

@bot.message_handler(func=lambda m: m.text and m.text.startswith("http"))
def url_handler(message):
    if "tiktok" in message.text or "youtube" in message.text or "instagram" in message.text or "facebook" in message.text:
        threading.Thread(target=download_media, args=(message.chat.id, message.text)).start()
    else:
        threading.Thread(target=shorten_url, args=(message.chat.id, message.text)).start()

# --- 🚀 24/7 Polling with Error Bypass ---
if __name__ == "__main__":
    print("Bot is starting 24/7 Mode...")
    while True:
        try:
            bot.polling(none_stop=True, interval=0, timeout=20)
        except Exception as e:
            time.sleep(5)
                                       
