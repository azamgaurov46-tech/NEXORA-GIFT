import os
import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from aiogram.types import Message, InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL")

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    keyboard = []

    if WEBAPP_URL:
        keyboard.append([
            InlineKeyboardButton(
                text="🎮 Открыть NEXORA GIFT",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ])

    await message.answer(
        "🔥 Добро пожаловать в NEXORA GIFT!\n\n"
        "Играй в Crash и PvP в демо-режиме.",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=keyboard)
        if keyboard else None
    )


@dp.message(Command("help"))
async def help_command(message: Message):
    await message.answer("Команда /start — открыть главное меню.")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
