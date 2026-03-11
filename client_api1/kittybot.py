# kittybot/kittybot.py

import logging
import os
import requests
from telebot import TeleBot, types
from dotenv import load_dotenv

# Загружаем переменные окружения
load_dotenv()

TOKEN = os.getenv('TOKEN')

if not TOKEN:
    raise ValueError('Токен не найден! Проверь файл .env')

bot = TeleBot(token=TOKEN)

# Настройка логирования
logging.basicConfig(
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
    level=logging.INFO,
)

URL = 'https://api.thecatapi.com/v1/images/search'


def get_new_image():
    try:
        response = requests.get(URL)
    except Exception as error:
        logging.error(f'Ошибка при запросе к основному API: {error}')
        new_url = 'https://api.thedogapi.com/v1/images/search'
        response = requests.get(new_url)

    response = response.json()
    random_cat = response[0].get('url')
    return random_cat


@bot.message_handler(commands=['start'])
def start(message):
    keyboard = types.ReplyKeyboardMarkup(resize_keyboard=True)
    button = types.KeyboardButton('Показать котика')
    keyboard.add(button)

    bot.send_message(
        chat_id=message.chat.id,
        text='Нажми кнопку, и я пришлю котика',
        reply_markup=keyboard
    )


@bot.message_handler(func=lambda message: message.text == 'Показать котика')
def send_cat(message):
    chat_id = message.chat.id

    bot.send_message(
        chat_id,
        'Разработчик: Никита МО03'
    )

    bot.send_photo(chat_id, get_new_image())


def main():
    bot.polling(none_stop=True)


if __name__ == '__main__':
    main()