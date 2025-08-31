from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
import uuid
from datetime import datetime
from db import get_db
from models.order import Order, OrderItem
from models.product import Product
from schemas.order import OrderCreate, Order as OrderSchema, OrderUpdate

router = APIRouter(prefix="/orders", tags=["orders"])

@router.post("/", response_model=OrderSchema)
def create_order(order_data: OrderCreate, db: Session = Depends(get_db)):
    """Создать новый заказ"""
    # Генерируем номер заказа
    order_number = f"ORD-{datetime.now().strftime('%Y%m%d')}-{str(uuid.uuid4())[:8].upper()}"
    
    # Вычисляем общую сумму заказа
    total_amount = 0
    order_items = []
    
    for item_data in order_data.items:
        product = db.query(Product).filter(Product.id == item_data.product_id, Product.is_active == True).first()
        if not product:
            raise HTTPException(status_code=404, detail=f"Товар с ID {item_data.product_id} не найден")
        
        if product.stock < item_data.quantity:
            raise HTTPException(status_code=400, detail=f"Недостаточно товара {product.name} на складе")
        
        total_amount += product.price * item_data.quantity
        order_items.append((product, item_data.quantity))
    
    # Создаем заказ
    order = Order(
        order_number=order_number,
        customer_name=order_data.customer_name,
        customer_contact=order_data.customer_contact,
        customer_address=order_data.customer_address,
        total_amount=total_amount,
        notes=order_data.notes
    )
    db.add(order)
    db.flush()  # Получаем ID заказа
    
    # Создаем элементы заказа
    for product, quantity in order_items:
        order_item = OrderItem(
            order_id=order.id,
            product_id=product.id,
            quantity=quantity,
            price=product.price
        )
        db.add(order_item)
        
        # Уменьшаем остаток на складе
        product.stock -= quantity
    
    db.commit()
    db.refresh(order)
    return order

@router.get("/", response_model=List[OrderSchema])
def get_orders(db: Session = Depends(get_db)):
    """Получить список заказов"""
    orders = db.query(Order).order_by(Order.created_at.desc()).all()
    return orders

@router.get("/{order_id}", response_model=OrderSchema)
def get_order(order_id: int, db: Session = Depends(get_db)):
    """Получить заказ по ID"""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Заказ не найден")
    return order

@router.patch("/{order_id}", response_model=OrderSchema)
def update_order(order_id: int, order_update: OrderUpdate, db: Session = Depends(get_db)):
    """Обновить статус заказа"""
    order = db.query(Order).filter(Order.id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Заказ не найден")
    
    if order_update.status:
        order.status = order_update.status
    if order_update.notes:
        order.notes = order_update.notes
    
    db.commit()
    db.refresh(order)
    return order
