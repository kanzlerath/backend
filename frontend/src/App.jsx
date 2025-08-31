import { useState, useEffect } from 'react'
import './App.css'

// API базовый URL
const API_BASE_URL = 'http://localhost:8000'

function App() {
  const [products, setProducts] = useState([])
  const [categories, setCategories] = useState([])
  const [loading, setLoading] = useState(true)
  const [selectedCategory, setSelectedCategory] = useState(null)

  // Инициализация Telegram Web App
  useEffect(() => {
    if (window.Telegram?.WebApp) {
      window.Telegram.WebApp.ready()
      window.Telegram.WebApp.expand()
    }
  }, [])

  // Загрузка данных
  useEffect(() => {
    fetchData()
  }, [])

  const fetchData = async () => {
    try {
      setLoading(true)
      
      // Загружаем категории
      const categoriesResponse = await fetch(`${API_BASE_URL}/categories`)
      const categoriesData = await categoriesResponse.json()
      setCategories(categoriesData)
      
      // Загружаем товары
      const productsResponse = await fetch(`${API_BASE_URL}/products`)
      const productsData = await productsResponse.json()
      setProducts(productsData)
      
    } catch (error) {
      console.error('Ошибка загрузки данных:', error)
    } finally {
      setLoading(false)
    }
  }

  const filteredProducts = selectedCategory 
    ? products.filter(product => product.category_id === selectedCategory)
    : products

  if (loading) {
    return (
      <div className="loading">
        <div className="spinner"></div>
        <p>Загрузка товаров...</p>
      </div>
    )
  }

  return (
    <div className="app">
      <header className="header">
        <h1>🛍️ Каталог товаров</h1>
        <div className="sync-btn" onClick={fetchData}>
          🔄
        </div>
      </header>

      {/* Категории */}
      <div className="categories">
        <button 
          className={`category-btn ${!selectedCategory ? 'active' : ''}`}
          onClick={() => setSelectedCategory(null)}
        >
          Все товары
        </button>
        {categories.map(category => (
          <button
            key={category.id}
            className={`category-btn ${selectedCategory === category.id ? 'active' : ''}`}
            onClick={() => setSelectedCategory(category.id)}
          >
            {category.name}
          </button>
        ))}
      </div>

      {/* Товары */}
      <div className="products">
        {filteredProducts.length === 0 ? (
          <div className="no-products">
            <p>Товары не найдены</p>
            <button onClick={fetchData} className="retry-btn">
              Обновить
            </button>
          </div>
        ) : (
          filteredProducts.map(product => (
            <div key={product.id} className="product-card">
              <div className="product-image">
                {product.image_url ? (
                  <img src={product.image_url} alt={product.name} />
                ) : (
                  <div className="placeholder-image">📦</div>
                )}
              </div>
              <div className="product-info">
                <h3>{product.name}</h3>
                {product.description && (
                  <p className="product-description">{product.description}</p>
                )}
                <div className="product-price">
                  <span className="price">{product.price} ₽</span>
                  <span className="stock">Остаток: {product.stock}</span>
                </div>
                <div className="product-status">
                  {product.stock > 0 ? (
                    <span className="in-stock">✅ В наличии</span>
                  ) : (
                    <span className="out-of-stock">❌ Нет в наличии</span>
                  )}
                </div>
              </div>
            </div>
          ))
        )}
      </div>

      {/* Информация о количестве товаров */}
      <div className="products-info">
        <p>Показано товаров: {filteredProducts.length} из {products.length}</p>
      </div>
    </div>
  )
}

export default App
