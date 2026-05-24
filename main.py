import os
import telebot

BOT_TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Bot chal raha hai ✅\nUse: /logo your idea")

@bot.message_handler(commands=['logo'])
def make_logo(message):
    text = message.text.replace('/logo', '').strip()
    if not text:
        bot.reply_to(message, "Bhejo: /logo tea shop")
        return
    bot.reply_to(message, f"✅ Logo ban raha hai: {text}")

bot.polling()
