from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from database.crud import get_categories_paginated, get_categories_count


phone_keyboard = ReplyKeyboardMarkup(
        keyboard=[
            [
               KeyboardButton(text="📞telefon raqam", request_contact=True) 
            ]
        ], resize_keyboard=True
)



CATEGORIES_PER_PAGE = 5
BUTTONS_PER_ROW = 2  # 1 qatorga 2 ta

def categories_keyboard(page: int = 1):
    total = get_categories_count()
    total_pages = (total + CATEGORIES_PER_PAGE - 1) // CATEGORIES_PER_PAGE

    if total_pages == 0:
        total_pages = 1

    if page < 1:
        page = 1
    if page > total_pages:
        page = total_pages

    offset = (page - 1) * CATEGORIES_PER_PAGE
    categories = get_categories_paginated(CATEGORIES_PER_PAGE, offset)

    buttons = []
    row = []

    for cat in categories:
        row.append(KeyboardButton(text=f"{cat['name']}|{cat['id']}"))
        if len(row) == BUTTONS_PER_ROW:
            buttons.append(row)
            row = []

    if row:  # qolgan tugmalar
        buttons.append(row)

    # NAVIGATION BUTTONS
    nav_row = []
    if page > 1:
        nav_row.append(KeyboardButton(text=f"⬅️ Oldingi|{page-1}"))
    if page < total_pages:
        nav_row.append(KeyboardButton(text=f"Keyingi ➡️|{page+1}"))
    if nav_row:
        buttons.append(nav_row)

    return ReplyKeyboardMarkup(
        keyboard=buttons,
        resize_keyboard=True
    )

