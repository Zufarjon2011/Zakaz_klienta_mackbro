import logging
from operator import imatmul

from aiogram import Bot, Dispatcher, types
from aiogram.types import ParseMode, ReplyKeyboardMarkup, KeyboardButton
from aiogram.contrib.middlewares.logging import LoggingMiddleware
import requests
from bs4 import BeautifulSoup as BS
import config

API_TOKEN = config.BOTTOKEN

logging.basicConfig(level=logging.INFO)
bot = Bot(token=API_TOKEN)
dp = Dispatcher(bot)
dp.middleware.setup(LoggingMiddleware())
main_menu_keyboard = ReplyKeyboardMarkup(resize_keyboard=True)
main_menu_keyboard.add(KeyboardButton("Get Parse Information"))

@dp.message_handler(commands=['start'])
async def send_welcome(message: types.Message):
    welcome_text = "I am bot that parses MackBro"
    await message.reply(welcome_text, reply_markup=main_menu_keyboard)

@dp.message_handler(lambda message: message.text == "Get Parse Information")
async def ask_for_city(message: types.Message):
    await message.reply("send me category that you\n"
                        "want to know \n"
                        "information about it!\n\n"
                        "noutbuki\n"
                        "aksessuary\n"
                        "smartfony-apple\n"
                        "planshety-apple")


@dp.message_handler(lambda message: message.text)
async def get_parse(message: types.Message):
    URL = "https://macbro.uz/collections/"
    HOST = URL + message.text

    html = requests.get(HOST).text
    soup = BS(html, "html.parser")
    block = soup.find_all("li", class_="column")
    for i in block:
        imya = i.find("a", class_="product-card-title").get_text()
        tsena = i.find("span", class_="amount").get_text()
        img_tag = i.find("img", class_="product-secondary-image")
        pic = img_tag["src"] if img_tag else None
        link = i.find("a", class_="product-featured-image-link aspect-ratio aspect-ratio--adapt")
        link2 = link["href"] if link else None
        print(f"\033[33m{imya}------\033[36m{tsena}----\033[35mhttps://macbro.uz/{link2}")
        await message.answer(f"{pic}---picture"
                             f"\n"
                             f"\n"
                             f"https://macbro.uz/{link2}\n"
                             f"⚙️Object Found!\n"
                             f"\n"
                             f"📛name: {imya}\n"
                             f"💵price: {tsena}")

if __name__ == '__main__':
    from aiogram import executor

    executor.start_polling(dp, skip_updates=True)