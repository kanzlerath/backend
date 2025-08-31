# ✅ Чек-лист деплоя в Telegram

## 📋 Что у вас уже готово:

### ✅ Локальная разработка
- [x] FastAPI бэкенд работает
- [x] React фронтенд работает  
- [x] Telegram Bot код готов
- [x] Тестовые данные добавлены
- [x] Git репозиторий инициализирован
- [x] Все файлы закоммичены

### ✅ Файлы для деплоя
- [x] `backend/railway.json` - конфигурация Railway
- [x] `backend/Procfile` - команда запуска
- [x] `backend/requirements.txt` - зависимости Python
- [x] `frontend/package.json` - зависимости Node.js
- [x] `.gitignore` - исключения для Git

## 🚀 Следующие шаги:

### 1. GitHub (2 минуты)
```bash
# Создайте репозиторий на GitHub: moysklad-telegram-store
# Затем выполните:
git remote add origin https://github.com/YOUR_USERNAME/moysklad-telegram-store.git
git branch -M main
git push -u origin main
```

### 2. Railway - Бэкенд (3 минуты)
1. Зарегистрируйтесь на [Railway](https://railway.app)
2. Создайте новый проект
3. Выберите "Deploy from GitHub repo"
4. Найдите ваш репозиторий
5. Настройте переменные окружения:
   ```
   BOT_TOKEN=ваш_токен_бота
   MOYSKLAD_API_TOKEN=ваш_токен_мойсклад
   ```

### 3. Vercel - Фронтенд (2 минуты)
1. Зарегистрируйтесь на [Vercel](https://vercel.com)
2. Создайте новый проект
3. Подключите GitHub репозиторий
4. Укажите папку `frontend`
5. Добавьте переменную:
   ```
   VITE_API_URL=https://ваш-backend-url.railway.app
   ```

### 4. Telegram Bot (2 минуты)
1. Напишите [@BotFather](https://t.me/BotFather)
2. Создайте бота: `/newbot`
3. Настройте Mini App: `/newapp`
4. Настройте кнопку: `/setmenubutton`

## 🎯 Результат:
- ✅ API работает на Railway
- ✅ Фронтенд работает на Vercel
- ✅ Telegram Bot готов к использованию
- ✅ Mini App открывается в Telegram

## 📚 Полезные файлы:
- `GIT_COMMANDS.md` - команды Git
- `GITHUB_SETUP.md` - настройка GitHub
- `QUICK_START.md` - быстрый старт
- `TELEGRAM_SETUP.md` - подробная инструкция

**Готово к деплою! Выполните шаги выше и получите работающий Telegram Bot!** 🚀
