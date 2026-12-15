import asyncio
from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton, WebAppInfo

BOT_TOKEN = "9285424465:AAHnEwJ8hP4ltHmamnJe8OgktNU6t_jftx8"
WEBAPP_URL = "https://rozimboyevjamshid706-star.github.io/tarix-app/"

# Faqat ruxsat etilgan foydalanuvchilar (begonalarga bot umuman javob bermaydi!)
ALLOWED_IDS = {7768899470}

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def cmd_start(message: types.Message):
    # Begona odam /start bossa — mutlaq jimlik (hech qanday javob qaytmaydi)
    if message.from_user.id not in ALLOWED_IDS:
        return

    # 1-xabar: Salomlashuv
    await message.answer(
        'Assalomu alaykum ! "TARIXCHI PEDAGOG" platformasiga xush kelibsiz !'
    )

    # 2-xabar: Yo'l xaritasi va tayyor kirish tugmasi
    kb = InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(
                    text="🏛 Platformaga kirish",
                    web_app=WebAppInfo(url=WEBAPP_URL)
                )
            ]
        ]
    )
    await message.answer(
        "Platformadan foydalanish uchun bu tugmani bosing",
        reply_markup=kb
    )

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())