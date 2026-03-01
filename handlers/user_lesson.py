from aiogram import Router, types, F
from database.crud import get_lesson


router = Router()



@router.callback_query(F.data.startswith("lesson_"))
async def lesson_selected(call: types.CallbackQuery):
    lesson_id = int(call.data.split("_")[1])
    lesson = get_lesson(lesson_id)

    if not lesson:
        await call.answer("Dars topilmadi", show_alert=True)
        return

    await call.message.answer_video(
        lesson["video_file_id"],
        caption=lesson["title"]
    )
    await call.answer()