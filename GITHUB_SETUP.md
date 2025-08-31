# 📤 Загрузка на GitHub для Railway

## 🚀 Быстрая настройка (3 минуты)

### 1. Создание репозитория на GitHub
1. Перейдите на [GitHub](https://github.com)
2. Нажмите "New repository"
3. Введите название: `moysklad-telegram-store`
4. Выберите "Public" (для бесплатного Railway)
5. **НЕ** ставьте галочки (README, .gitignore, license)
6. Нажмите "Create repository"

### 2. Загрузка кода на GitHub
```bash
# Добавьте удаленный репозиторий (замените YOUR_USERNAME на ваше имя пользователя)
git remote add origin https://github.com/YOUR_USERNAME/moysklad-telegram-store.git

# Загрузите код
git branch -M main
git push -u origin main
```

### 3. Настройка Railway
1. Перейдите на [Railway](https://railway.app)
2. Нажмите "New Project"
3. Выберите "Deploy from GitHub repo"
4. Найдите ваш репозиторий `moysklad-telegram-store`
5. Нажмите "Deploy Now"

### 4. Настройка переменных окружения в Railway
В настройках проекта добавьте:
```
BOT_TOKEN=ваш_токен_бота
MOYSKLAD_API_TOKEN=ваш_токен_мойсклад
DATABASE_URL=postgresql://... (Railway создаст автоматически)
```

### 5. Настройка папки для деплоя
В Railway настройках:
- **Source Directory**: `backend`
- **Start Command**: `python run.py`

## 🔗 Полезные команды

### Обновление кода
```bash
git add .
git commit -m "Обновление кода"
git push
```

### Проверка статуса
```bash
git status
git log --oneline
```

### Просмотр удаленных репозиториев
```bash
git remote -v
```

## 📋 Чек-лист

- [ ] Репозиторий создан на GitHub
- [ ] Код загружен в репозиторий
- [ ] Проект создан в Railway
- [ ] Переменные окружения настроены
- [ ] Деплой успешно завершен
- [ ] API доступен по URL

## 🎯 Результат

После выполнения всех шагов у вас будет:
- ✅ Код в GitHub репозитории
- ✅ Автоматический деплой на Railway
- ✅ Работающий API для Telegram Bot
- ✅ Готовность к подключению фронтенда

**Теперь можете настраивать Telegram Bot!** 🚀
