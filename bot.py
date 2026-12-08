
import os
import telebot
import requests
from telebot import types
from dotenv import load_dotenv
import random

load_dotenv()
bot = telebot.TeleBot(os.getenv('API_KEY'))

@bot.message_handler(commands=['start'])
def start_message(message):
    markup = types.ReplyKeyboardMarkup(resize_keyboard=True, row_width=2)

    item1 = types.KeyboardButton("ХАБР")
    item2 = types.KeyboardButton("Stackoverflow")
    item3 = types.KeyboardButton("MDN")
    item4 = types.KeyboardButton("Тест")
    item5 = types.KeyboardButton("Анкета")
    item6 = types.KeyboardButton("Закрыть")
    item7 = types.KeyboardButton("API")

    markup.add(item1, item2, item3, item4, item5, item6, item7)

    bot.send_message(
        message.chat.id,
        'Выберите действие:',
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: message.text == "ХАБР")
def habr_click(message):
    bot.send_message(
        message.chat.id,
        "https://habr.com/ru/feed/",
        disable_web_page_preview=True
    )

@bot.message_handler(func=lambda message: message.text == "Stackoverflow")
def stackoverflow_click(message):
    bot.send_message(
        message.chat.id,
        "https://ru.stackoverflow.com/",
        disable_web_page_preview=True
    )

@bot.message_handler(func=lambda message: message.text == "MDN")
def mdn_click(message):
    bot.send_message(
        message.chat.id,
        "https://developer.mozilla.org/ru/",
        disable_web_page_preview=True
    )

@bot.message_handler(func=lambda message: message.text == "Тест")
def test_click(message):
    bot.send_message(
        message.chat.id,
        "Список сайтов:\n\n"
        "ХАБР: https://habr.com/ru/feed/\n"
        "Stackoverflow: https://ru.stackoverflow.com/\n"
        "MDN: https://developer.mozilla.org/ru/",
        disable_web_page_preview=True
    )

@bot.message_handler(func=lambda message: message.text == "Анкета")
def anketa_start(message):
    msg = bot.send_message(message.chat.id, "Как тебя зовут?")
    bot.register_next_step_handler(msg, get_name)

def get_name(message):
    name = message.text

    msg = bot.send_message(
        message.chat.id,
        "Приятно познакомиться, " + name + ". Сколько тебе лет?"
    )

    bot.register_next_step_handler(msg, get_age, name)

def get_age(message, name):
    age = message.text

    bot.send_message(
        message.chat.id,
        "Тебя зовут " + name + ", тебе " + age + " лет!"
    )

@bot.message_handler(func=lambda message: message.text == "Закрыть")
def close_keyboard(message):
    markup = types.ReplyKeyboardRemove()

    bot.send_message(
        message.chat.id,
        "Клавиатура скрыта",
        reply_markup=markup
    )

@bot.message_handler(func=lambda message: message.text == "API")
def api_request(message):
    try:
        user_id = random.randint(1, 100)
        response = requests.get(
            f"https://dummyjson.com/users/{user_id}",
            timeout=10
        )
        response.raise_for_status()
        data = response.json()

        bot.send_message(
            message.chat.id,
            "Ответ сервера:\n\n"
            "Имя: " + data["firstName"] + "\n"
            "Фамилия: " + data["lastName"] + "\n"
            "Email: " + data["email"]
        )

    except requests.RequestException:
        bot.send_message(
            message.chat.id,
            "Ошибка API"
        )

bot.infinity_polling()
