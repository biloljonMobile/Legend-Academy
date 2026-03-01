from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext

from database.crud import add_course, get_categories_count, get_categories_paginated
from states.admin_states import AddCourse

router = Router()


CATEGORIES_PER_PAGE = 6


# ADD COURSE BOSILGANDA 1-SAHIFA OCHILADI
@router.callback_query(F.data == "add_course")
async def choose_category(call: types.CallbackQuery):
    await show_categories_page(call, page=1)
    await call.answer()


# PAGINATION
@router.callback_query(F.data.startswith("cat_page_"))
async def paginate_categories(call: types.CallbackQuery):
    page = int(call.data.split("_")[-1])
    await show_categories_page(call, page)
    await call.answer()


# SAHIFANI CHIQARISH FUNKSIYASI
async def show_categories_page(call: types.CallbackQuery, page: int):
    total = get_categories_count()

    if total == 0:
        await call.message.answer("❌ Avval bo'lim qo'shing")
        return

    total_pages = (total + CATEGORIES_PER_PAGE - 1) // CATEGORIES_PER_PAGE

    if page < 1:
        page = 1
    if page > total_pages:
        page = total_pages

    offset = (page - 1) * CATEGORIES_PER_PAGE
    categories = get_categories_paginated(CATEGORIES_PER_PAGE, offset)

    keyboard = []
    row = []

    # 3 ta ustun (3x2)
    for cat in categories:
        row.append(
            types.InlineKeyboardButton(
                text=cat["name"],
                callback_data=f"select_cat_{cat['id']}"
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
                callback_data=f"cat_page_{page-1}"
            )
        )

    nav_row.append(
        types.InlineKeyboardButton(
            text=f"{page}/{total_pages}",
            callback_data="ignore"
        )
    )

    if page < total_pages:
        nav_row.append(
            types.InlineKeyboardButton(
                text="➡️",
                callback_data=f"cat_page_{page+1}"
            )
        )

    keyboard.append(nav_row)

    await call.message.edit_text(
        "📚 Bo'limni tanlang:",
        reply_markup=types.InlineKeyboardMarkup(inline_keyboard=keyboard)
    )


# SAHIFA RAQAMI BOSILGANDA HECH NIMA QILMASLIK
@router.callback_query(F.data == "ignore")
async def ignore_callback(call: types.CallbackQuery):
    await call.answer()


# CATEGORY TANLANGANDA
@router.callback_query(F.data.startswith("select_cat_"))
async def enter_course_name(call: types.CallbackQuery, state: FSMContext):
    category_id = int(call.data.split("_")[-1])

    await state.update_data(category_id=category_id)
    await state.set_state(AddCourse.name)

    await call.message.answer("📚 Kurs nomini yuboring:")
    await call.answer()


# KURSNI SAQLASH
@router.message(AddCourse.name)
async def save_course(message: types.Message, state: FSMContext):
    data = await state.get_data()

    add_course(data["category_id"], message.text.strip())

    await message.answer("✅ Kurs qo'shildi")
    await state.clear()