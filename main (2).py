import telebot
import os

# Bot tokens
USER_BOT_TOKEN = "8155600379:AAEw3G0i_p2vxWPS4Euhhv3wm6G4S1AsWaU"  # ইউজার বট
ADMIN_BOT_TOKEN = "7553131186:AAHutciXTCWTYnXAWRPJ3mOSXanwX-I5V0c"  # অ্যাডমিন বট
ADMIN_CHAT_ID = "6682672151"  # তোমার অ্যাডমিন চ্যাট আইডি

bot = telebot.TeleBot(USER_BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "✅ বট চালু আছে! /withdraw লিখে উইথড্র করতে পারো।")

@bot.message_handler(commands=['withdraw'])
def withdraw(message):
    bot.reply_to(message, "💰 আপনার Binance UID এবং পরিমাণ লিখুন (যেমন: 123456789, 200)")

@bot.message_handler(func=lambda m: "," in m.text)
def process_withdraw(message):
    try:
        uid, amount = message.text.split(",")
        uid = uid.strip()
        amount = amount.strip()
        
        # অ্যাডমিন বটে ডেটা পাঠানো
        admin_bot = telebot.TeleBot(ADMIN_BOT_TOKEN)
        admin_bot.send_message(
            ADMIN_CHAT_ID,
            f"📥 নতুন উইথড্র অনুরোধ\n👤 User: {message.from_user.first_name}\n💳 Binance UID: {uid}\n💰 Amount: {amount} BananaS31"
        )
        bot.reply_to(message, "✅ আপনার অনুরোধ জমা হয়েছে।")
    except Exception as e:
        bot.reply_to(message, "❌ অনুরোধ সঠিকভাবে দিন (যেমন: 123456789, 200)")

print("Bot is running...")
bot.infinity_polling()