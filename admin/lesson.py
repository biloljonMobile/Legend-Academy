from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext

from states.admin_states import AddLesson
from database.crud import add_lesson, get_courses_paginated, get_courses_count

router = Router()


COURSES_PER_PAGE = 6


# ADD LESSON BOSILGANDA 1-SAHIFA OCHILADI
@router.callback_query(F.data == "add_lesson")
async def choose_course(call: types.CallbackQuery):
    await show_courses_page(call, page=1)
    await call.answer()


# PAGINATION
@router.callback_query(F.data.startswith("course_page_"))
async def paginate_courses(call: types.CallbackQuery):
    page = int(call.data.split("_")[-1])
    await show_courses_page(call, page)
    await call.answer()


# SAHIFA CHIQARISH FUNKSIYASI
async def show_courses_page(call: types.CallbackQuery, page: int):
    total = get_courses_count()

    if total == 0:
        await call.message.answer("❌ Avval kurs qo'shing")
        return

    total_pages = (total + COURSES_PER_PAGE - 1) // COURSES_PER_PAGE

    if page < 1:
        page = 1
    if page > total_pages:
        page = total_pages

    offset = (page - 1) * COURSES_PER_PAGE
    courses = get_courses_paginated(COURSES_PER_PAGE, offset)

    keyboard = []
    row = []

    # 3 ustun (3x2)
    for course in courses:
        row.append(
            types.InlineKeyboardButton(
                text=course["name"],
                callback_data=f"select_course_{course['id']}"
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
                callback_data=f"course_page_{page-1}"
            )
        )

    nav_row.append(
        types.InlineKeyboardButton(
            text=f"{page}/{total_pages}",
            callback_data="ignore_course"
        )
    )

    if page < total_pages:
        nav_row.append(
            types.InlineKeyboardButton(
                text="➡️",
                callback_data=f"course_page_{page+1}"
            )
        )

    keyboard.append(nav_row)

    await call.message.edit_text(
        "🎬 Kursni tanlang:",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=keyboard)
    )


# SAHIFA RAQAMI BOSILGANDA HECH NIMA QILMASLIK
@router.callback_query(F.data == "ignore_course")
async def ignore_course(call: types.CallbackQuery):
    await call.answer()


# COURSE TANLANGANDA
@router.callback_query(F.data.startswith("select_course_"))
async def enter_lesson_title(call: types.CallbackQuery, state: FSMContext):
    course_id = int(call.data.split("_")[-1])

    await state.update_data(course_id=course_id)
    await state.set_state(AddLesson.title)

    await call.message.answer("🎬 Video nomini yuboring:")
    await call.answer()


# VIDEO NOMI
@router.message(AddLesson.title, F.text)
async def ask_video(message: types.Message, state: FSMContext):
    if not message.text:
        await message.answer("❌ Iltimos, faqat matn yuboring (video nomi).")
        return

    await state.update_data(title=message.text.strip())
    await message.answer("📹 Videoni yuboring:")
    await state.set_state(AddLesson.video)


# VIDEONI SAQLASH
@router.message(AddLesson.video)
async def save_lesson(message: types.Message, state: FSMContext):
    if not message.video:
        await message.answer("❌ Video yuboring!")
        return

    data = await state.get_data()

    add_lesson(
        data["course_id"],
        data["title"],
        message.video.file_id
    )

    await message.answer("✅ Video qo'shildi")
    await state.clear()