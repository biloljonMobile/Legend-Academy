from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext

from states.admin_states import AddCategory
from database.crud import add_category, get_category_by_name


router = Router()



@router.callback_query(F.data == "add_category")
async def add_category_handler(call: types.CallbackQuery, state: FSMContext):
    await call.answer()
    await call.message.answer("📁 Bo'lim nomini yuboring:")
    await state.set_state(AddCategory.name)


@router.message(AddCategory.name)
async def save_category(message: types.Message, state: FSMContext):
    name = message.text.strip()

    existing = get_category_by_name(name)

    if existing:
        await message.answer("❌ Bunday bo'lim mavjud!")
        return

    add_category(name)
    await message.answer("✅ Bo'lim qo'shildi")
    await state.clear()