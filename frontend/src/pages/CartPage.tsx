import { useEffect, useState } from 'react'
import { Link, useNavigate } from 'react-router-dom'
import { getProduct, withdraw } from '../api'
import { useCart } from '../context/CartContext'
import { useAuth } from '../context/AuthContext'
import type { Product } from '../types'
import { ApiError } from '../api/client'

export default function CartPage() {
  const { cart, removeItem, updateQty, clearCart } = useCart()
  const { user } = useAuth()
  const navigate = useNavigate()
  const [products, setProducts] = useState<Record<number, Product>>({})
  const [checkoutMsg, setCheckoutMsg] = useState('')
  const [checkoutLoading, setCheckoutLoading] = useState(false)

  const ids = Object.keys(cart).map(Number)

  useEffect(() => {
    ids.forEach(id => {
      if (products[id]) return
      getProduct(id).then(p => setProducts(prev => ({ ...prev, [id]: p }))).catch(() => {})
    })
  }, [JSON.stringify(ids)])

  const total = ids.reduce((sum, id) => {
    const p = products[id]
    return p ? sum + p.price * cart[id] : sum
  }, 0)

  const checkout = async () => {
    if (!user) { navigate('/login'); return }
    setCheckoutLoading(true)
    setCheckoutMsg('')
    try {
      await withdraw(total)
      clearCart()
      setCheckoutMsg('Оплата прошла успешно!')
    } catch (e) {
      if (e instanceof ApiError && e.status === 400) {
        setCheckoutMsg('Недостаточно средств на кошельке')
      } else {
        setCheckoutMsg('Ошибка оплаты')
      }
    } finally {
      setCheckoutLoading(false)
    }
  }

  if (ids.length === 0 && !checkoutMsg) {
    return (
      <div className="empty-page">
        <h2>Корзина пуста</h2>
        <Link to="/catalog" className="btn btn-primary">Перейти в каталог</Link>
      </div>
    )
  }

  return (
    <div className="cart-page">
      <h2>Корзина</h2>

      {checkoutMsg && (
        <div className={`checkout-msg ${checkoutMsg.includes('успешно') ? 'success' : 'error-msg'}`}>
          {checkoutMsg}
          {checkoutMsg.includes('успешно') && (
            <Link to="/catalog" className="btn btn-primary" style={{ marginLeft: 16 }}>
              Продолжить покупки
            </Link>
          )}
        </div>
      )}

      {ids.length > 0 && (
        <>
          <div className="cart-items">
            {ids.map(id => {
              const p = products[id]
              const qty = cart[id]
              return (
                <div key={id} className="cart-item">
                  <div className="cart-item-info">
                    <span className="cart-item-name">{p ? p.name : `Товар #${id}`}</span>
                    <span className="cart-item-price">{p ? `${p.price} ₽` : '...'}</span>
                  </div>
                  <div className="cart-item-controls">
                    <button className="qty-btn" onClick={() => updateQty(id, qty - 1)}>−</button>
                    <span className="qty-value">{qty}</span>
                    <button className="qty-btn" onClick={() => updateQty(id, qty + 1)}>+</button>
                    <button className="btn-remove" onClick={() => removeItem(id)}>✕</button>
                  </div>
                  <span className="cart-item-subtotal">
                    {p ? `${(p.price * qty).toFixed(2)} ₽` : ''}
                  </span>
                </div>
              )
            })}
          </div>

          <div className="cart-summary">
            <span className="cart-total">Итого: <strong>{total.toFixed(2)} ₽</strong></span>
            {!user && (
              <p className="auth-link">
                <Link to="/login">Войдите</Link>, чтобы оплатить
              </p>
            )}
            <button
              className="btn btn-primary"
              onClick={checkout}
              disabled={checkoutLoading || !user}
            >
              {checkoutLoading ? 'Оплата...' : 'Оплатить с кошелька'}
            </button>
          </div>
        </>
      )}
    </div>
  )
}
