
import os
import telebot
from dotenv import load_dotenv

load_dotenv()
bot = telebot.TeleBot(os.getenv('API_KEY'))

@bot.message_handler(commands=['start'])
def start_message(message):
    bot.send_message(
        message.chat.id,
        "Привет! Отправь мне текст и я повторю его обратно."
    )

@bot.message_handler(content_types=['voice'])
def voice_message(message):
    bot.send_message(
        message.chat.id,
        "Я не могу обрабатывать голосовые сообщения"
    )

@bot.message_handler(content_types=['text'])
def text_message(message):
    bot.send_message(
        message.chat.id,
        message.text
    )

bot.infinity_polling()
