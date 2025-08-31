# 🚀 Деплой на Railway (Бесплатно)

## Быстрый деплой бэкенда

### 1. Подготовка
1. Зарегистрируйтесь на [Railway](https://railway.app)
2. Подключите GitHub репозиторий

### 2. Настройка проекта
1. Создайте новый проект в Railway
2. Выберите "Deploy from GitHub repo"
3. Выберите ваш репозиторий
4. Укажите папку `backend` как source directory

### 3. Переменные окружения
Добавьте в Railway:
```
DATABASE_URL=postgresql://...
MOYSKLAD_API_TOKEN=your_token_here
```

### 4. Деплой
Railway автоматически определит Python проект и установит зависимости.

## Деплой фронтенда на Vercel

### 1. Подготовка
1. Зарегистрируйтесь на [Vercel](https://vercel.com)
2. Подключите GitHub репозиторий

### 2. Настройка
1. Создайте новый проект
2. Выберите папку `frontend`
3. Framework Preset: Vite
4. Build Command: `npm run build`
5. Output Directory: `dist`

### 3. Переменные окружения
Добавьте:
```
VITE_API_URL=https://your-backend-url.railway.app
```

### 4. Деплой
Vercel автоматически задеплоит ваш фронтенд.

## Альтернативы

### Render (бесплатно)
- Backend: https://render.com
- Frontend: https://render.com/static-sites

### Netlify (бесплатно)
- Frontend: https://netlify.com

### Heroku (платно)
- Backend: https://heroku.com
