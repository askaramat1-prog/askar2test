from decouple import config
from aiogram import Bot

token = config("BOT_TOKEN")

bot = Bot(token=token)