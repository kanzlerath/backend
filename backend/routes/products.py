from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List, Optional
from db import get_db
from models.product import Product
from models.category import Category
from schemas.product import Product as ProductSchema
from services.moysklad import MoySkladService

router = APIRouter(prefix="/products", tags=["products"])

@router.get("/", response_model=List[ProductSchema])
def get_products(
    db: Session = Depends(get_db),
    category_id: Optional[int] = Query(None, description="Фильтр по категории"),
    limit: int = Query(100, le=1000, description="Количество товаров"),
    offset: int = Query(0, ge=0, description="Смещение")
):
    """Получить список товаров"""
    query = db.query(Product).filter(Product.is_active == True)
    
    if category_id:
        query = query.filter(Product.category_id == category_id)
    
    products = query.offset(offset).limit(limit).all()
    return products

@router.get("/{product_id}", response_model=ProductSchema)
def get_product(product_id: int, db: Session = Depends(get_db)):
    """Получить товар по ID"""
    product = db.query(Product).filter(Product.id == product_id, Product.is_active == True).first()
    if not product:
        raise HTTPException(status_code=404, detail="Товар не найден")
    return product

@router.post("/sync")
def sync_products(db: Session = Depends(get_db)):
    """Синхронизировать товары из МойСклад"""
    try:
        moy_sklad = MoySkladService()
        moy_sklad.sync_products_to_db(db)
        return {"message": "Синхронизация завершена успешно"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Ошибка синхронизации: {str(e)}")
