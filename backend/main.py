from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db import engine, Base
from routes import products, categories, orders

# Создаем таблицы в БД
Base.metadata.create_all(bind=engine)

# Создаем FastAPI приложение
app = FastAPI(
    title="МойСклад Telegram Store API",
    description="API для Telegram Mini App витрины товаров из МойСклад",
    version="1.0.0"
)

# Настройка CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # В продакшене указать конкретные домены
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Подключаем роуты
app.include_router(products.router)
app.include_router(categories.router)
app.include_router(orders.router)

@app.get("/")
def read_root():
    return {"message": "МойСклад Telegram Store API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
