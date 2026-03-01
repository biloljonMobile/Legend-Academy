from aiogram import Router, types, F
from aiogram.filters import Command

from config import ADMIN_ID
from buttons.inline import admin_menu


router = Router()


@router.message(Command("admin"))
async def admin_handler(message: types.Message):
    if message.from_user.id in ADMIN_ID:
        await message.answer("👑 Admin panel", reply_markup=admin_menu())

