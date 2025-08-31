import asyncio
import logging
from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode
from config import BOT_TOKEN, BOT_NAME
from handlers import start, menu

# Настройка логирования
logging.basicConfig(level=logging.INFO)

async def main():
    """Главная функция бота"""
    
    if not BOT_TOKEN:
        print("❌ Ошибка: BOT_TOKEN не найден!")
        print("Создайте файл .env и добавьте BOT_TOKEN=your_token_here")
        return
    
    # Создаем объекты бота и диспетчера
    bot = Bot(token=BOT_TOKEN, parse_mode=ParseMode.HTML)
    dp = Dispatcher()
    
    # Регистрируем роутеры
    dp.include_router(start.router)
    dp.include_router(menu.router)
    
    # Обработчик ошибок
    @dp.errors()
    async def errors_handler(update, exception):
        logging.error(f"Ошибка при обработке {update}: {exception}")
    
    print(f"🤖 Запуск бота: {BOT_NAME}")
    print("✅ Бот готов к работе!")
    print("📱 Напишите /start в Telegram для тестирования")
    
    # Запускаем бота
    try:
        await dp.start_polling(bot)
    except KeyboardInterrupt:
        print("\n🛑 Бот остановлен")
    finally:
        await bot.session.close()

if __name__ == "__main__":
    asyncio.run(main())
