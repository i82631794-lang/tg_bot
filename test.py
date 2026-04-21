import logging
import aiogram
import asyncio
import os
import dotenv
dotenv.load_dotenv(".env")
logging.basicConfig(level = logging.INFO)
bot = aiogram.Bot(os.getenv("TG_TOKEN"))
dp = aiogram.Dispatcher()
async def main():
    await dp.start_polling(bot)
asyncio.run(main())

    
