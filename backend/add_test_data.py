from db import SessionLocal, engine
from models.category import Category
from models.product import Product
from models.order import Order, OrderItem
from sqlalchemy import text

def add_test_data():
    db = SessionLocal()
    
    try:
        # Очищаем существующие данные
        db.execute(text("DELETE FROM order_items"))
        db.execute(text("DELETE FROM orders"))
        db.execute(text("DELETE FROM products"))
        db.execute(text("DELETE FROM categories"))
        db.commit()
        
        # Создаем категории
        categories = [
            Category(
                moysklad_id="cat_1",
                name="Электроника",
                description="Смартфоны, планшеты, ноутбуки"
            ),
            Category(
                moysklad_id="cat_2", 
                name="Одежда",
                description="Мужская и женская одежда"
            ),
            Category(
                moysklad_id="cat_3",
                name="Книги", 
                description="Художественная и техническая литература"
            )
        ]
        
        for category in categories:
            db.add(category)
        db.commit()
        
        # Получаем ID категорий
        electronics = db.query(Category).filter(Category.name == "Электроника").first()
        clothing = db.query(Category).filter(Category.name == "Одежда").first()
        books = db.query(Category).filter(Category.name == "Книги").first()
        
        # Создаем товары
        products = [
            Product(
                moysklad_id="prod_1",
                name="iPhone 15 Pro",
                description="Новейший смартфон от Apple с мощным процессором и отличной камерой",
                price=99990.0,
                stock=15,
                category_id=electronics.id,
                image_url="https://via.placeholder.com/300x200/007AFF/FFFFFF?text=iPhone+15+Pro"
            ),
            Product(
                moysklad_id="prod_2",
                name="MacBook Air M2",
                description="Легкий и мощный ноутбук с процессором Apple M2",
                price=149990.0,
                stock=8,
                category_id=electronics.id,
                image_url="https://via.placeholder.com/300x200/000000/FFFFFF?text=MacBook+Air+M2"
            ),
            Product(
                moysklad_id="prod_3",
                name="Джинсы Levi's 501",
                description="Классические джинсы прямого кроя",
                price=8990.0,
                stock=25,
                category_id=clothing.id,
                image_url="https://via.placeholder.com/300x200/0066CC/FFFFFF?text=Levi's+501"
            ),
            Product(
                moysklad_id="prod_4",
                name="Футболка Nike",
                description="Спортивная футболка из дышащей ткани",
                price=2990.0,
                stock=0,  # Нет в наличии
                category_id=clothing.id,
                image_url="https://via.placeholder.com/300x200/FF0000/FFFFFF?text=Nike+T-Shirt"
            ),
            Product(
                moysklad_id="prod_5",
                name="Война и мир",
                description="Роман-эпопея Льва Толстого",
                price=1290.0,
                stock=12,
                category_id=books.id,
                image_url="https://via.placeholder.com/300x200/8B4513/FFFFFF?text=War+and+Peace"
            ),
            Product(
                moysklad_id="prod_6",
                name="Python для начинающих",
                description="Учебник по программированию на Python",
                price=1890.0,
                stock=20,
                category_id=books.id,
                image_url="https://via.placeholder.com/300x200/3776AB/FFFFFF?text=Python+Book"
            ),
            Product(
                moysklad_id="prod_7",
                name="AirPods Pro",
                description="Беспроводные наушники с шумоподавлением",
                price=24990.0,
                stock=5,
                category_id=electronics.id,
                image_url="https://via.placeholder.com/300x200/000000/FFFFFF?text=AirPods+Pro"
            ),
            Product(
                moysklad_id="prod_8",
                name="Кроссовки Adidas",
                description="Спортивные кроссовки для бега",
                price=12990.0,
                stock=18,
                category_id=clothing.id,
                image_url="https://via.placeholder.com/300x200/000000/FFFFFF?text=Adidas+Shoes"
            )
        ]
        
        for product in products:
            db.add(product)
        
        db.commit()
        
        print("✅ Тестовые данные успешно добавлены!")
        print(f"📁 Категорий: {len(categories)}")
        print(f"📦 Товаров: {len(products)}")
        
    except Exception as e:
        print(f"❌ Ошибка при добавлении данных: {e}")
        db.rollback()
    finally:
        db.close()

if __name__ == "__main__":
    add_test_data()
