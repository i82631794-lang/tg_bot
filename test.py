import logging
import aiogram
import asyncio
import os
import dotenv
from aiogram.types import Message
from aiogram.filters.command import Command



dotenv.load_dotenv(".env")
logging.basicConfig(level = logging.INFO)
bot = aiogram.Bot(os.getenv("TG_TOKEN"))
dp = aiogram.Dispatcher()


@dp.message(Command("start"))
async def start(message: Message):
    await message.answer("Привет, мир")


async def main():
    await dp.start_polling(bot)
asyncio.run(main())

    
