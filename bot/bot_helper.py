from aiogram import Bot
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from os import getenv

class BotHelper:
    _instance = None
    
    @classmethod
    def get_bot(cls):
        if cls._instance is None:
            token = getenv("BOT_TOKEN")
            if token is None:
                raise ValueError("Error: BOT_TOKEN not found")
            cls._instance = Bot(token=token,default=DefaultBotProperties(parse_mode=ParseMode.HTML))

        return cls._instance