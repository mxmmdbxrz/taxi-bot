import asyncio
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

TOKEN = "8525860187:AAEtEtvQxsSHkGdOUa23mdc9Od4_27YUnSY"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Привет! Я бот такси 🚕")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
