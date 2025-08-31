from aiogram import Router, types
from aiogram.filters import Text
from config import MINI_APP_URL

router = Router()

@router.callback_query(Text("about"))
async def about_bot(callback: types.CallbackQuery):
    """Обработчик кнопки 'О боте'"""
    
    about_text = """
🤖 **МойСклад Витрина Bot**

Этот бот позволяет просматривать каталог товаров из МойСклад прямо в Telegram.

**Возможности:**
• 📦 Просмотр товаров
• 🏷️ Фильтрация по категориям  
• 💰 Актуальные цены
• 📱 Удобный интерфейс

**Технологии:**
• Backend: FastAPI + Python
• Frontend: React + Telegram Web App
• Интеграция: МойСклад API

Для открытия каталога нажмите кнопку ниже 👇
    """
    
    keyboard = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [
                types.InlineKeyboardButton(
                    text="🛍️ Открыть каталог",
                    web_app=types.WebAppInfo(url=MINI_APP_URL)
                )
            ],
            [
                types.InlineKeyboardButton(
                    text="🔙 Назад",
                    callback_data="back_to_start"
                )
            ]
        ]
    )
    
    await callback.message.edit_text(
        about_text,
        reply_markup=keyboard,
        parse_mode="Markdown"
    )

@router.callback_query(Text("back_to_start"))
async def back_to_start(callback: types.CallbackQuery):
    """Возврат к главному меню"""
    from handlers.start import cmd_start
    await cmd_start(callback.message)
    await callback.answer()
