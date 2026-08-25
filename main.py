import asyncio
from handlers import commands, book
from aiogram import Dispatcher
from config import bot
from db.main_db import init_db


dp = Dispatcher()

dp.include_router(commands.router)
dp.include_router(book.router)


async def main():
    await init_db()
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())