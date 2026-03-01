from aiogram import Router, types, F
from buttons.default import categories_keyboard
from database.crud import get_courses_count_by_category, get_courses_by_category_paginated

router = Router()


# PAGINATION

COURSES_PER_PAGE = 6


# CATEGORY TANLANGANDA
@router.message(F.text.contains("|"))
async def category_selected(message: types.Message):
    if "Oldingi" in message.text or "Keyingi" in message.text:
        page = int(message.text.split("|")[-1])
        await message.answer(
            "📚 Bo'limlar:",
            reply_markup=categories_keyboard(page)
        )
        return

    category_id = int(message.text.split("|")[-1])
    await show_courses_page(message, category_id, page=1)


# PAGINATION
@router.callback_query(F.data.startswith("user_course_page_"))
async def paginate_user_courses(call: types.CallbackQuery):
    data = call.data.split("_")
    category_id = int(data[3])
    page = int(data[4])

    await show_courses_page(call.message, category_id, page, call)
    await call.answer()


# KURSLARNI CHIQARISH FUNKSIYASI
async def show_courses_page(message, category_id: int, page: int, call=None):
    total = get_courses_count_by_category(category_id)

    if total == 0:
        await message.answer("❌ Bu bo'limda kurs yo'q")
        return

    total_pages = (total + COURSES_PER_PAGE - 1) // COURSES_PER_PAGE

    if page < 1:
        page = 1
    if page > total_pages:
        page = total_pages

    offset = (page - 1) * COURSES_PER_PAGE
    courses = get_courses_by_category_paginated(
        category_id,
        COURSES_PER_PAGE,
        offset
    )

    keyboard = []
    row = []

    # 3 ustun (3x2 grid)
    for course in courses:
        row.append(
            types.InlineKeyboardButton(
                text=course["name"],
                callback_data=f"course_{course['id']}"
            )
        )

        if len(row) == 3:
            keyboard.append(row)
            row = []

    if row:
        keyboard.append(row)

    # NAVIGATION
    nav_row = []

    if page > 1:
        nav_row.append(
            types.InlineKeyboardButton(
                text="⬅️",
                callback_data=f"user_course_page_{category_id}_{page-1}"
            )
        )

    nav_row.append(
        types.InlineKeyboardButton(
            text=f"{page}/{total_pages}",
            callback_data="ignore_user"
        )
    )

    if page < total_pages:
        nav_row.append(
            types.InlineKeyboardButton(
                text="➡️",
                callback_data=f"user_course_page_{category_id}_{page+1}"
            )
        )

    keyboard.append(nav_row)

    markup = types.InlineKeyboardMarkup(inline_keyboard=keyboard)

    if call:
        await message.edit_text("📚 Kursni tanlang:", reply_markup=markup)
    else:
        await message.answer("📚 Kursni tanlang:", reply_markup=markup)


@router.callback_query(F.data == "ignore_user")
async def ignore_user(call: types.CallbackQuery):
    await call.answer()
