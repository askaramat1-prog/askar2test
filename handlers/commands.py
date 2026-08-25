from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

router_commands = Router()


@router_commands.message(Command("start"))
async def start_handler(message: Message):
    await message.answer("здравствуйте")


@router_commands.message(Command("help"))
async def help_handler(message: Message):
    await message.answer(f"команды:\n/start\n/help")