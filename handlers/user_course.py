from aiogram import Router, types, F
from database.crud import get_lessons_count_by_course, get_lessons_by_course_paginated


router = Router()


LESSONS_PER_PAGE = 6


# COURSE BOSILGANDA 1-SAHIFA OCHILADI
@router.callback_query(F.data.startswith("course_"))
async def course_selected(call: types.CallbackQuery):
    course_id = int(call.data.split("_")[1])
    await show_lessons_page(call, course_id, page=1)
    await call.answer()


# PAGINATION
@router.callback_query(F.data.startswith("lesson_page_"))
async def paginate_lessons(call: types.CallbackQuery):
    data = call.data.split("_")
    course_id = int(data[2])
    page = int(data[3])

    await show_lessons_page(call, course_id, page)
    await call.answer()


# SAHIFA CHIQARISH FUNKSIYASI
async def show_lessons_page(call: types.CallbackQuery, course_id: int, page: int):
    total = get_lessons_count_by_course(course_id)

    if total == 0:
        await call.message.answer("❌ Bu kursda dars yo'q")
        return

    total_pages = (total + LESSONS_PER_PAGE - 1) // LESSONS_PER_PAGE

    if page < 1:
        page = 1
    if page > total_pages:
        page = total_pages

    offset = (page - 1) * LESSONS_PER_PAGE
    lessons = get_lessons_by_course_paginated(
        course_id,
        LESSONS_PER_PAGE,
        offset
    )

    keyboard = []
    row = []

    # 3 ustun (3x2)
    for lesson in lessons:
        row.append(
            types.InlineKeyboardButton(
                text=lesson["title"],
                callback_data=f"lesson_{lesson['id']}"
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
                callback_data=f"lesson_page_{course_id}_{page-1}"
            )
        )

    nav_row.append(
        types.InlineKeyboardButton(
            text=f"{page}/{total_pages}",
            callback_data="ignore_lesson"
        )
    )

    if page < total_pages:
        nav_row.append(
            types.InlineKeyboardButton(
                text="➡️",
                callback_data=f"lesson_page_{course_id}_{page+1}"
            )
        )

    keyboard.append(nav_row)

    await call.message.edit_text(
        "🎬 Darsni tanlang:",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=keyboard)
    )


@router.callback_query(F.data == "ignore_lesson")
async def ignore_lesson(call: types.CallbackQuery):
    await call.answer()
