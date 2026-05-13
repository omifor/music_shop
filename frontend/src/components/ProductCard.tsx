import type { Product } from '../types'
import { useCart } from '../context/CartContext'

interface Props {
  product: Product
}

export default function ProductCard({ product }: Props) {
  const { addItem, cart } = useCart()
  const inCart = cart[product.id] ?? 0

  return (
    <div className="product-card">
      <div className="product-img">
        {product.image_url
          ? <img src={product.image_url} alt={product.name} />
          : <div className="product-img-placeholder">🎸</div>}
      </div>

      <div className="product-info">
        <span className="product-category">{product.category.name}</span>
        <h3 className="product-name">{product.name}</h3>
        {product.description && <p className="product-desc">{product.description}</p>}
        <div className="product-footer">
          <span className="product-price">{product.price.toFixed(2)} ₽</span>
          <button
            className={`btn ${inCart ? 'btn-secondary' : 'btn-primary'}`}
            onClick={() => addItem(product)}
          >
            {inCart ? `В корзине (${inCart})` : 'В корзину'}
          </button>
        </div>
      </div>
    </div>
  )
}
