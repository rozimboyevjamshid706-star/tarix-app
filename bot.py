import asyncio
import os

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo
from dotenv import load_dotenv

load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
WEBAPP_URL = os.getenv("WEBAPP_URL", "https://example.com")

# Faqat shu ID botdan foydalana oladi
ALLOWED_USERS = {7768899470}

dp = Dispatcher()


@dp.message()
async def handle_all_messages(message: types.Message):
    # Begona foydalanuvchilarni butunlay e'tiborsiz qoldirish
    if not message.from_user or message.from_user.id not in ALLOWED_USERS:
        return

    if message.text == "/start":
        kb = InlineKeyboardMarkup(inline_keyboard=[[
            InlineKeyboardButton(
                text="📚 Testlarni boshlash",
                web_app=WebAppInfo(url=WEBAPP_URL)
            )
        ]])
        await message.answer(
            "Assalomu alaykum! Tarix bo'yicha tayyorgarlik boshlandi.",
            reply_markup=kb
        )


async def main():
    bot = Bot(token=BOT_TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())