import asyncio
from app.handlers.jobs import router as jobs_router

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from aiogram.client.default import DefaultBotProperties

from app.config.settings import BOT_TOKEN
from app.handlers.start import router as start_router

bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(
        parse_mode=ParseMode.HTML
    )
)

dp = Dispatcher()

dp.include_router(start_router)
dp.include_router(jobs_router)

async def main():
    print("🚀 JobVerse AI Started...")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())