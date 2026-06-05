import telebot
from telebot import types

BOT_TOKEN = "8637093637:AAFwAslaad1nRmxsevnbMbRfY4QZmA538rw"
ADMIN_ID = 7581091220

bot = telebot.TeleBot(BOT_TOKEN)

# Foydalanuvchi ma'lumotlarini vaqtincha saqlash
user_data = {}

@bot.message_handler(commands=['start'])
def start(message):
    user_id = message.from_user.id
    user_data[user_id] = {}

    markup = types.ReplyKeyboardRemove()
    bot.send_message(
        message.chat.id,
        "Assalomu alaykum! 👋\n\n"
        "Murojaat botiga xush kelibsiz! 🌟\n\n"
        "Sizga yordam berishdan mamnunmiz. Iltimos, avval to'liq ism, familiya va sharafingizni kiriting:\n\n"
        "📝 *Misol: Karimov Jasur Alisherovich*",
        parse_mode="Markdown",
        reply_markup=markup
    )
    bot.register_next_step_handler(message, get_full_name)

def get_full_name(message):
    user_id = message.from_user.id
    user_data[user_id]['full_name'] = message.text

    bot.send_message(
        message.chat.id,
        f"Rahmat, {message.text.split()[0]}! 😊\n\n"
        "📞 Endi iltimos, bog'lanish uchun telefon raqamingizni kiriting:\n\n"
        "📝 *Misol: +998901234567*",
        parse_mode="Markdown"
    )
    bot.register_next_step_handler(message, get_phone)

def get_phone(message):
    user_id = message.from_user.id
    user_data[user_id]['phone'] = message.text

    bot.send_message(
        message.chat.id,
        "✍️ Ajoyib! Endi murojaatingizni batafsil yozing:\n\n"
        "Muammongizni yoki savolingizni to'liq bayon qiling, biz sizga albatta yordam beramiz! 🤝"
    )
    bot.register_next_step_handler(message, get_murojaat)

def get_murojaat(message):
    user_id = message.from_user.id
    user_data[user_id]['murojaat'] = message.text

    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, one_time_keyboard=True)
    markup.add(types.KeyboardButton("✅ Ha"), types.KeyboardButton("❌ Yo'q"))

    bot.send_message(
        message.chat.id,
        "📋 Murojaatingizni qabul qildik!\n\n"
        "Murojaatingizni tasdiqlaysizmi?\n\n"
        "✅ *Ha* — yuborish\n"
        "❌ *Yo'q* — qaytadan yozish",
        parse_mode="Markdown",
        reply_markup=markup
    )
    bot.register_next_step_handler(message, confirm_murojaat)

def confirm_murojaat(message):
    user_id = message.from_user.id

    if "Ha" in message.text or "ha" in message.text.lower():
        data = user_data.get(user_id, {})

        # Adminga yuborish
        admin_text = (
            "📨 *Yangi murojaat keldi!*\n\n"
            f"👤 *Ism, familiya, sharaf:* {data.get('full_name', '-')}\n"
            f"📞 *Telefon:* {data.get('phone', '-')}\n"
            f"🆔 *Telegram ID:* `{user_id}`\n"
            f"👤 *Username:* @{message.from_user.username or 'yo\'q'}\n\n"
            f"📝 *Murojaat matni:*\n{data.get('murojaat', '-')}"
        )

        try:
            bot.send_message(ADMIN_ID, admin_text, parse_mode="Markdown")
        except Exception as e:
            print(f"Admin ga yuborishda xato: {e}")

        markup = types.ReplyKeyboardRemove()
        bot.send_message(
            message.chat.id,
            "✅ Murojaatingiz muvaffaqiyatli yuborildi!\n\n"
            "⏳ Men murojaatingizni yubordim, javobini kuting.\n\n"
            "Tez orada siz bilan bog'lanishadi! 🤝",
            reply_markup=markup
        )

        # Ma'lumotni tozalash
        user_data.pop(user_id, None)

    else:
        markup = types.ReplyKeyboardRemove()
        bot.send_message(
            message.chat.id,
            "🔄 Xech gap yo'q! Qaytadan boshlaylik.\n\n"
            "Iltimos /start buyrug'ini bosing.",
            reply_markup=markup
        )
        user_data.pop(user_id, None)

print("Bot ishga tushdi! ✅")
bot.polling(none_stop=True)
