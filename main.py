import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message

# The bot token comes from @BotFather. It is read from an environment variable,
# so it never appears in the code:
#   PowerShell:      $env:BOT_TOKEN = "123456:ABC..."
#   Linux / macOS:   export BOT_TOKEN="123456:ABC..."
TOKEN = os.environ.get("BOT_TOKEN")
if not TOKEN:
    raise SystemExit("Set the BOT_TOKEN environment variable first (token from @BotFather).")

bot = Bot(token=TOKEN)
dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Привет! Я бот такси 🚕")


async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
