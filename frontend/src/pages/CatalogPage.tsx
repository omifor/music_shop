import { useEffect, useState } from 'react'
import { getCategories, getProducts, getProductsByCategory } from '../api'
import type { Category, Product } from '../types'
import ProductCard from '../components/ProductCard'

export default function CatalogPage() {
  const [products, setProducts] = useState<Product[]>([])
  const [categories, setCategories] = useState<Category[]>([])
  const [selectedCategory, setSelectedCategory] = useState<number | null>(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')

  useEffect(() => {
    getCategories().then(setCategories).catch(() => {})
  }, [])

  useEffect(() => {
    setLoading(true)
    setError('')
    const fetch = selectedCategory
      ? getProductsByCategory(selectedCategory)
      : getProducts()
    fetch
      .then(data => setProducts(data.products))
      .catch(() => setError('Не удалось загрузить товары'))
      .finally(() => setLoading(false))
  }, [selectedCategory])

  return (
    <div className="catalog-page">
      <aside className="sidebar">
        <h3>Категории</h3>
        <ul className="category-list">
          <li
            className={selectedCategory === null ? 'active' : ''}
            onClick={() => setSelectedCategory(null)}
          >
            Все товары
          </li>
          {categories.map(cat => (
            <li
              key={cat.id}
              className={selectedCategory === cat.id ? 'active' : ''}
              onClick={() => setSelectedCategory(cat.id)}
            >
              {cat.name}
            </li>
          ))}
        </ul>
      </aside>

      <main className="products-grid-wrap">
        {loading && <p className="status-msg">Загрузка...</p>}
        {error && <p className="error-msg">{error}</p>}
        {!loading && !error && products.length === 0 && (
          <p className="status-msg">Товары не найдены</p>
        )}
        <div className="products-grid">
          {products.map(p => (
            <ProductCard key={p.id} product={p} />
          ))}
        </div>
      </main>
    </div>
  )
}
