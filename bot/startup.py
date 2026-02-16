from os import getenv
import asyncio
from bot_helper import BotHelper

from dispatcher import dp

from logger import logger

TOKEN = getenv("BOT_TOKEN")

async def main():
    if not TOKEN:
        logger.fatal("BOT_TOKEN is not set")
        raise RuntimeError("BOT_TOKEN is not set")
    
    bot = BotHelper.get_bot()
    logger.info("Starting bot...")
    try:
        await dp.start_polling(bot)
    finally:
        logger.info("Closing bot...")
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())