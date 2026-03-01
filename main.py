import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties

from config import TOKEN
from database.crud import setup_db

from handlers import start, user_category, user_course, user_lesson, support
from admin import admin, broadcast, category, course, lesson, users_list


async def main():
    setup_db()
    logging.basicConfig(level=logging.INFO)

    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    dp = Dispatcher()
    

    dp.include_router(start.router)
    dp.include_router(support.router)
    dp.include_router(user_category.router)
    dp.include_router(user_course.router)
    dp.include_router(user_lesson.router)
    
    dp.include_router(admin.router)
    dp.include_router(broadcast.router)
    dp.include_router(category.router)
    dp.include_router(course.router)
    dp.include_router(lesson.router)
    dp.include_router(users_list.router)


    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())