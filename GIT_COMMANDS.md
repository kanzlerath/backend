# 🚀 Git команды для деплоя

## 📤 Загрузка на GitHub

### 1. Создайте репозиторий на GitHub
- Перейдите на https://github.com
- Нажмите "New repository"
- Название: `moysklad-telegram-store`
- Выберите "Public"
- **НЕ** ставьте галочки
- Нажмите "Create repository"

### 2. Выполните эти команды:
```bash
# Добавьте удаленный репозиторий (замените YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/moysklad-telegram-store.git

# Загрузите код
git branch -M main
git push -u origin main
```

## 🔄 Обновление кода

### Добавить изменения:
```bash
git add .
git commit -m "Описание изменений"
git push
```

### Проверить статус:
```bash
git status
git log --oneline
```

## 🎯 Что загружается в репозиторий:

✅ **Бэкенд** (папка `backend/`)
- FastAPI приложение
- Модели данных
- API роуты
- Интеграция с МойСклад

✅ **Фронтенд** (папка `frontend/`)
- React приложение
- Telegram Mini App

✅ **Telegram Bot** (папка `bot/`)
- Aiogram бот
- Обработчики команд

✅ **Документация**
- README файлы
- Инструкции по деплою

❌ **НЕ загружается:**
- Файлы `.env` (содержат секреты)
- База данных `*.db`
- `node_modules/`
- `__pycache__/`

## 🚀 После загрузки на GitHub:

1. **Railway** - для бэкенда
2. **Vercel** - для фронтенда  
3. **Telegram Bot** - настройка бота

**Готово! Теперь можете деплоить на Railway!** 🎉
