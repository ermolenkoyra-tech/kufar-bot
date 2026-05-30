import os
import telebot

TOKEN = os.environ.get("TOKEN")
CHAT_ID = os.environ.get("CHAT_ID")

bot = telebot.TeleBot(TOKEN)

if TOKEN and CHAT_ID:
    bot.send_message(CHAT_ID, "Куфар-бот запущен 🚀")
else:
    print("TOKEN или CHAT_ID не заданы")
