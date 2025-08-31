import requests
import os
from typing import List, Dict, Any
from dotenv import load_dotenv

load_dotenv()

class MoySkladService:
    def __init__(self):
        self.base_url = "https://api.moysklad.ru/api/remap/1.2"
        self.api_token = os.getenv("MOYSKLAD_API_TOKEN")
        self.headers = {
            "Authorization": f"Bearer {self.api_token}",
            "Content-Type": "application/json"
        }
    
    def _make_request(self, endpoint: str, params: Dict = None) -> Dict[str, Any]:
        """Выполняет запрос к API МойСклад"""
        url = f"{self.base_url}/{endpoint}"
        response = requests.get(url, headers=self.headers, params=params)
        response.raise_for_status()
        return response.json()
    
    def get_products(self, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
        """Получает список товаров из МойСклад"""
        params = {
            "limit": limit,
            "offset": offset
        }
        response = self._make_request("entity/product", params)
        return response.get("rows", [])
    
    def get_categories(self, limit: int = 100, offset: int = 0) -> List[Dict[str, Any]]:
        """Получает список категорий из МойСклад"""
        params = {
            "limit": limit,
            "offset": offset
        }
        response = self._make_request("entity/productfolder", params)
        return response.get("rows", [])
    
    def get_product_stock(self, product_id: str) -> int:
        """Получает остаток товара на складе"""
        try:
            response = self._make_request(f"report/stock/all")
            for item in response.get("rows", []):
                if item.get("meta", {}).get("href", "").endswith(f"/{product_id}"):
                    return item.get("quantity", 0)
        except Exception:
            pass
        return 0
    
    def sync_products_to_db(self, db_session):
        """Синхронизирует товары из МойСклад в локальную БД"""
        from models.product import Product
        from models.category import Category
        
        # Сначала синхронизируем категории
        categories_data = self.get_categories()
        for cat_data in categories_data:
            category = db_session.query(Category).filter(
                Category.moysklad_id == cat_data["id"]
            ).first()
            
            if not category:
                category = Category(
                    moysklad_id=cat_data["id"],
                    name=cat_data["name"],
                    description=cat_data.get("description", "")
                )
                db_session.add(category)
            else:
                category.name = cat_data["name"]
                category.description = cat_data.get("description", "")
        
        db_session.commit()
        
        # Затем синхронизируем товары
        products_data = self.get_products()
        for prod_data in products_data:
            # Получаем остаток
            stock = self.get_product_stock(prod_data["id"])
            
            # Находим категорию
            category_id = None
            if prod_data.get("productFolder"):
                category = db_session.query(Category).filter(
                    Category.moysklad_id == prod_data["productFolder"]["id"]
                ).first()
                if category:
                    category_id = category.id
            
            product = db_session.query(Product).filter(
                Product.moysklad_id == prod_data["id"]
            ).first()
            
            if not product:
                product = Product(
                    moysklad_id=prod_data["id"],
                    name=prod_data["name"],
                    description=prod_data.get("description", ""),
                    price=prod_data.get("salePrices", [{}])[0].get("value", 0) / 100,  # Цена в копейках
                    stock=stock,
                    category_id=category_id
                )
                db_session.add(product)
            else:
                product.name = prod_data["name"]
                product.description = prod_data.get("description", "")
                product.price = prod_data.get("salePrices", [{}])[0].get("value", 0) / 100
                product.stock = stock
                product.category_id = category_id
        
        db_session.commit()
