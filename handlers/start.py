from aiogram import Router, types, F
from aiogram.filters import CommandStart

from database.crud import add_user, get_user
from buttons.default import phone_keyboard, categories_keyboard


router = Router()


@router.message(CommandStart())
async def start_handler(message: types.Message):
    user_id = message.from_user.id
    full_name = message.from_user.full_name
    user = get_user(user_id)
    if user:
        await message.answer(f"""🌟 <b>Xush kelibsiz, {full_name}!</b>

🎓 Siz allaqachon <b>bizning platformamiz a'zosisiz</b>.

🚀 Bu yerda sizni kutmoqda:
• Eng sifatli video kurslar  
• Doimiy yangilanadigan materiallar  
• Qulay va tezkor o'rganish tizimi  
• Admin bilan bevosita aloqa  

💎 Bilimga sarmoya — eng katta foyda!

📚 Kerakli bo'limni tanlang va rivojlanishni boshlang 👇""",reply_markup=categories_keyboard(page=1))
    else:
        await message.answer(f"""👋 <b>Assalomu alaykum, {full_name}!</b>

🚀 Siz zamonaviy va professional ta'lim platformasiga xush kelibsiz!

Bu yerda siz:
🎓 Amaliy va sifatli kurslar  
📈 Tez va samarali o'rganish tizimi  
🤝 Doimiy qo'llab-quvvatlash  

✨ Barcha imkoniyatlardan foydalanish uchun
iltimos, ro'yxatdan o'ting.

📲 Telefon raqamingizni yuboring 👇""", reply_markup=phone_keyboard)



@router.message(F.contact)
async def contact_handler(message: types.Message):
    user_id = message.from_user.id
    full_name = message.from_user.full_name
    username = message.from_user.username
    phone_number = message.contact.phone_number
    add_user(user_id, full_name, username, phone_number)
    await message.answer(
        f"""🎉 <b>Tabriklaymiz, {full_name}!</b>

✅ Siz muvaffaqiyatli ro'yxatdan o'tdingiz
va platformamiz a'zosi bo'ldingiz.

🚀 Endi siz uchun ochiq:
• Barcha kurslar
• Maxsus materiallar
• Tezkor admin aloqasi

🔥 Endi harakatni boshlash vaqti!

📚 Kerakli yo'nalishni tanlang 👇""",
        reply_markup=categories_keyboard(page=1)
    )




