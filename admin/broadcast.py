from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from states.admin_states import Broadcast
from database.crud import get_all_users

router = Router()



@router.callback_query(F.data == "broadcast")
async def start_broadcast(call: types.CallbackQuery, state: FSMContext):
    await state.set_state(Broadcast.message)
    await call.message.answer(
        "📢 Reklamani yuboring.\n\n"
        "Text, rasm, video, caption bilan — qanday yuborsangiz shunday boradi."
    )
    await call.answer()



@router.message(Broadcast.message)
async def send_broadcast(message: types.Message, state: FSMContext):
    users = get_all_users()

    success = 0
    failed = 0

    for user in users:
        try:
            await message.bot.copy_message(
                chat_id=user["user_id"],
                from_chat_id=message.chat.id,
                message_id=message.message_id
            )
            success += 1
        except:
            failed += 1

    await message.answer(
        f"✅ Reklama yuborildi!\n\n"
        f"✔ Yuborildi: {success}\n"
        f"❌ Xato: {failed}"
    )

    await state.clear()