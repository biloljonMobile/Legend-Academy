from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext

from states.admin_states import SupportState
from config import ADMIN_ID

router = Router()




@router.message(F.text == "/support")
async def support_start(message: types.Message, state: FSMContext):
    await state.set_state(SupportState.waiting_message)
    await message.answer("✍️ Adminga yubormoqchi bo'lgan xabaringizni yozing:")


@router.message(SupportState.waiting_message)
async def send_to_admin(message: types.Message, state: FSMContext, bot):
    user = message.from_user

    caption = (
        f"📩 YANGI MUROJAAT\n\n"
        f"👤 Ism: {user.full_name}\n"
        f"🆔 ID: {user.id}\n"
        f"🔗 Username: @{user.username}\n\n"
        f"💬 Xabar:"
    )

    keyboard = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [
                types.InlineKeyboardButton(
                    text="✍️ Javob berish",
                    callback_data=f"reply_{user.id}"
                )
            ]
        ]
    )

    for admin in ADMIN_ID:

        # TEXT
        if message.text:
            await bot.send_message(
                admin,
                caption + f"\n\n{message.text}",
                reply_markup=keyboard
            )

        # PHOTO
        elif message.photo:
            await bot.send_photo(
                admin,
                photo=message.photo[-1].file_id,
                caption=caption + f"\n\n{message.caption or ''}",
                reply_markup=keyboard
            )

        # VIDEO
        elif message.video:
            await bot.send_video(
                admin,
                video=message.video.file_id,
                caption=caption + f"\n\n{message.caption or ''}",
                reply_markup=keyboard
            )

        # DOCUMENT
        elif message.document:
            await bot.send_document(
                admin,
                document=message.document.file_id,
                caption=caption + f"\n\n{message.caption or ''}",
                reply_markup=keyboard
            )

        # ANIMATION (GIF)
        elif message.animation:
            await bot.send_animation(
                admin,
                animation=message.animation.file_id,
                caption=caption + f"\n\n{message.caption or ''}",
                reply_markup=keyboard
            )

        else:
            await bot.forward_message(
                admin,
                message.chat.id,
                message.message_id
            )

    await message.answer("✅ Xabaringiz adminga yuborildi!")
    await state.clear()


# ================= ADMIN SIDE =================

@router.callback_query(F.data.startswith("reply_"))
async def admin_reply_start(call: types.CallbackQuery, state: FSMContext):
    user_id = int(call.data.split("_")[1])

    if call.from_user.id not in ADMIN_ID:
        await call.answer("❌ Siz admin emassiz!", show_alert=True)
        return

    await state.update_data(reply_to=user_id)
    await state.set_state(SupportState.admin_reply)

    await call.message.answer("✍️ Userga javob yozing:")
    await call.answer()


@router.message(SupportState.admin_reply)
async def send_reply_to_user(message: types.Message, state: FSMContext, bot):
    if message.from_user.id not in ADMIN_ID:
        return

    data = await state.get_data()
    user_id = data.get("reply_to")

    if not user_id:
        await state.clear()
        return

    # TEXT
    if message.text:
        await bot.send_message(
            user_id,
            f"📩 Admin javobi:\n\n{message.text}"
        )

    # PHOTO
    elif message.photo:
        await bot.send_photo(
            user_id,
            photo=message.photo[-1].file_id,
            caption=f"📩 Admin javobi:\n\n{message.caption or ''}"
        )

    # VIDEO
    elif message.video:
        await bot.send_video(
            user_id,
            video=message.video.file_id,
            caption=f"📩 Admin javobi:\n\n{message.caption or ''}"
        )

    # DOCUMENT
    elif message.document:
        await bot.send_document(
            user_id,
            document=message.document.file_id,
            caption=f"📩 Admin javobi:\n\n{message.caption or ''}"
        )

    # GIF
    elif message.animation:
        await bot.send_animation(
            user_id,
            animation=message.animation.file_id,
            caption=f"📩 Admin javobi:\n\n{message.caption or ''}"
        )

    else:
        await bot.forward_message(
            user_id,
            message.chat.id,
            message.message_id
        )

    await message.answer("✅ Javob yuborildi!")
    await state.clear()