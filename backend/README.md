# Backend - МойСклад Telegram Store API

## Описание
FastAPI бэкенд для Telegram Mini App витрины товаров из МойСклад.

## Установка и запуск

### 1. Установка зависимостей
```bash
pip install -r requirements.txt
```

### 2. Настройка переменных окружения
Скопируйте `env.example` в `.env` и заполните необходимые переменные:
```bash
cp env.example .env
```

Переменные окружения:
- `DATABASE_URL` - URL базы данных (по умолчанию SQLite)
- `MOYSKLAD_API_TOKEN` - API токен МойСклад

### 3. Запуск сервера
```bash
python run.py
```

Сервер будет доступен по адресу: http://localhost:8000

## API Endpoints

### Товары
- `GET /products` - Получить список товаров
- `GET /products/{product_id}` - Получить товар по ID
- `POST /products/sync` - Синхронизировать товары из МойСклад

### Категории
- `GET /categories` - Получить список категорий
- `GET /categories/{category_id}` - Получить категорию по ID

### Заказы
- `GET /orders` - Получить список заказов
- `GET /orders/{order_id}` - Получить заказ по ID
- `POST /orders` - Создать новый заказ
- `PATCH /orders/{order_id}` - Обновить статус заказа

## Документация API
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Структура проекта
```
backend/
├── main.py              # Главный файл приложения
├── db.py                # Настройки базы данных
├── run.py               # Скрипт запуска
├── requirements.txt     # Зависимости
├── models/              # SQLAlchemy модели
│   ├── product.py
│   ├── category.py
│   └── order.py
├── schemas/             # Pydantic схемы
│   ├── product.py
│   ├── category.py
│   └── order.py
├── routes/              # API роуты
│   ├── products.py
│   ├── categories.py
│   └── orders.py
└── services/            # Бизнес-логика
    └── moysklad.py      # Интеграция с МойСклад
```
