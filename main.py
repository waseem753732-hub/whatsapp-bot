Got it 👍 Here’s the full code. Copy and paste this into `main.py` on GitHub:

import os
import telebot

BOT_TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.reply_to(message, "Hello! I am your logo & thumbnail maker bot.\n\nCommands:\n/logo <text> - To create a logo\n/thumbnail <text> - To create a thumbnail")

@bot.message_handler(commands=['logo'])
def make_logo(message):
    text = message.text.replace('/logo', '').strip()
    if not text:
        bot.reply_to(message, "Please send text for the logo. Example: /logo MyBrand")
        return
    bot.reply_to(message, f"Creating logo for: {text}")
    # We’ll connect image generation here later

@bot.message_handler(commands=['thumbnail'])
def make_thumbnail(message):
    text = message.text.replace('/thumbnail', '').strip()
    if not text:
        bot.reply_to(message, "Please send text for the thumbnail. Example: /thumbnail My Video")
        return
    bot.reply_to(message, f"Creating thumbnail for: {text}")

bot.polling()

