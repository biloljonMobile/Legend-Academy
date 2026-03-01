from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def admin_menu():
    keyboard = InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="📁 Bo'lim qo'shish", callback_data="add_category"),
            InlineKeyboardButton(text="📚 Kurs qo'shish", callback_data="add_course")
        ],
        [
            InlineKeyboardButton(text="🎬 Video qo'shish", callback_data="add_lesson")
        ],
        [
            InlineKeyboardButton(text="👥 Userlar", callback_data="users_list"),
            InlineKeyboardButton(text="📢 Reklama", callback_data="broadcast")
        ]
    ])

    return keyboard