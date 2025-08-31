from aiogram import Router, types
from aiogram.filters import Command
from config import BOT_DESCRIPTION, MINI_APP_URL

router = Router()

@router.message(Command("start"))
async def cmd_start(message: types.Message):
    """Обработчик команды /start"""
    
    # Создаем кнопку для открытия Mini App
    keyboard = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [
                types.InlineKeyboardButton(
                    text="🛍️ Открыть каталог товаров",
                    web_app=types.WebAppInfo(url=MINI_APP_URL)
                )
            ],
            [
                types.InlineKeyboardButton(
                    text="ℹ️ О боте",
                    callback_data="about"
                )
            ]
        ]
    )
    
    await message.answer(
        BOT_DESCRIPTION,
        reply_markup=keyboard
    )
