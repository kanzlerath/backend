# Telegram Bot для Mini App Витрины

## Создание и настройка бота

### 1. Создание бота в Telegram
1. Напишите [@BotFather](https://t.me/BotFather) в Telegram
2. Отправьте команду `/newbot`
3. Выберите имя для бота (например: "МойСклад Витрина")
4. Выберите username (например: `moysklad_store_bot`)
5. Сохраните полученный токен

### 2. Настройка Mini App
1. Напишите [@BotFather](https://t.me/BotFather) команду `/newapp`
2. Выберите вашего бота
3. Введите название Mini App (например: "Каталог товаров")
4. Загрузите иконку (512x512px)
5. Добавьте краткое описание
6. Получите ссылку на Mini App

### 3. Настройка Web App
1. Отправьте [@BotFather](https://t.me/BotFather) команду `/setmenubutton`
2. Выберите вашего бота
3. Введите текст кнопки (например: "Открыть каталог")
4. Введите URL вашего Mini App (после деплоя)

## Структура бота
```
bot/
├── main.py              # Главный файл бота
├── config.py            # Конфигурация
├── handlers/            # Обработчики команд
│   ├── __init__.py
│   ├── start.py         # Команда /start
│   └── menu.py          # Меню бота
└── requirements.txt     # Зависимости
```

## Запуск бота
```bash
cd bot
pip install -r requirements.txt
python main.py
```
