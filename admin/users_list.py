from aiogram import Router, types, F
from database.crud import get_users_paginated, get_users_count

router = Router()

USERS_PER_PAGE = 5


# =========================
# USERS LIST START
# =========================
@router.callback_query(F.data == "users_list")
async def users_handler(call: types.CallbackQuery):
    await show_users_page(call, page=1)
    await call.answer()


# =========================
# PAGE NAVIGATION
# =========================
@router.callback_query(F.data.startswith("users_page_"))
async def users_pagination(call: types.CallbackQuery):
    page = int(call.data.split("_")[-1])
    await show_users_page(call, page)
    await call.answer()


# =========================
# SHOW PAGE FUNCTION
# =========================
async def show_users_page(call, page: int):
    total_users = get_users_count()
    total_pages = (total_users + USERS_PER_PAGE - 1) // USERS_PER_PAGE

    if page < 1:
        page = 1
    if page > total_pages:
        page = total_pages

    offset = (page - 1) * USERS_PER_PAGE
    users = get_users_paginated(USERS_PER_PAGE, offset)

    text = f"👥 <b>Userlar ro'yxati</b>\n"
    text += f"📊 Jami: {total_users}\n"
    text += f"📄 Sahifa: {page}/{total_pages}\n\n"

    for user in users:
        text += (
            f"🆔 <b>ID:</b> {user['user_id']}\n"
            f"👤 <b>Ism:</b> {user['full_name']}\n"
            f"🔗 <b>Username:</b> @{user['username']}\n"
            f"📞 <b>Telefon:</b> {user['phone_number']}\n"
            f"🕒 <b>Ro'yxatdan o'tgan:</b> {user['created_at']}\n"
            f"{'—'*25}\n"
        )

    # NAV BUTTONS
    buttons = []

    if page > 1:
        buttons.append(
            types.InlineKeyboardButton(
                text="⬅️ Oldingi",
                callback_data=f"users_page_{page-1}"
            )
        )

    if page < total_pages:
        buttons.append(
            types.InlineKeyboardButton(
                text="Keyingi ➡️",
                callback_data=f"users_page_{page+1}"
            )
        )

    keyboard = types.InlineKeyboardMarkup(inline_keyboard=[buttons] if buttons else [])

    await call.message.answer(
        text,
        reply_markup=keyboard,
        parse_mode="HTML"
    )