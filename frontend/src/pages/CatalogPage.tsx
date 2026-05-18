import { useEffect, useRef, useState } from 'react'
import { getCategories, getProducts, getProductsByCategory, searchProducts } from '../api'
import type { Category, Product } from '../types'
import ProductCard from '../components/ProductCard'

export default function CatalogPage() {
  const [products, setProducts] = useState<Product[]>([])
  const [categories, setCategories] = useState<Category[]>([])
  const [selectedCategory, setSelectedCategory] = useState<number | null>(null)
  const [query, setQuery] = useState('')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState('')
  const debounceRef = useRef<ReturnType<typeof setTimeout> | null>(null)

  useEffect(() => {
    getCategories().then(setCategories).catch(() => {})
  }, [])

  useEffect(() => {
    if (debounceRef.current) clearTimeout(debounceRef.current)

    debounceRef.current = setTimeout(() => {
      setLoading(true)
      setError('')

      const req = query.trim()
        ? searchProducts(query.trim())
        : selectedCategory
          ? getProductsByCategory(selectedCategory)
          : getProducts()

      req
        .then(data => setProducts(data.products))
        .catch(() => setError('Не удалось загрузить товары'))
        .finally(() => setLoading(false))
    }, query.trim() ? 300 : 0)
  }, [query, selectedCategory])

  const handleCategoryClick = (id: number | null) => {
    setQuery('')
    setSelectedCategory(id)
  }

  return (
    <div className="catalog-page">
      <aside className="sidebar">
        <h3>Категории</h3>
        <ul className="category-list">
          <li
            className={selectedCategory === null && !query ? 'active' : ''}
            onClick={() => handleCategoryClick(null)}
          >
            Все товары
          </li>
          {categories.map(cat => (
            <li
              key={cat.id}
              className={selectedCategory === cat.id && !query ? 'active' : ''}
              onClick={() => handleCategoryClick(cat.id)}
            >
              {cat.name}
            </li>
          ))}
        </ul>
      </aside>

      <main className="products-grid-wrap">
        <div className="search-bar">
          <input
            type="text"
            placeholder="Поиск товаров..."
            value={query}
            onChange={e => setQuery(e.target.value)}
            className="search-input"
          />
          {query && (
            <button className="search-clear" onClick={() => setQuery('')}>✕</button>
          )}
        </div>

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
