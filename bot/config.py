import os
from dotenv import load_dotenv

load_dotenv()

# Telegram Bot токен (получите у @BotFather)
BOT_TOKEN = os.getenv("BOT_TOKEN", "")

# URL вашего Mini App (после деплоя)
MINI_APP_URL = os.getenv("MINI_APP_URL", "https://your-mini-app-url.com")

# Название бота
BOT_NAME = "МойСклад Витрина"

# Описание
BOT_DESCRIPTION = """
🛍️ Добро пожаловать в каталог товаров!

Здесь вы можете:
• Просматривать товары из МойСклад
• Фильтровать по категориям
• Узнавать цены и наличие

Нажмите кнопку ниже, чтобы открыть каталог 👇
"""
