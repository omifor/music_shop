import { createContext, useContext, useState, useEffect, ReactNode } from 'react'
import type { Product } from '../types'

// cart is stored as { product_id: quantity }
type CartMap = Record<number, number>

interface CartCtx {
  cart: CartMap
  addItem: (product: Product, qty?: number) => void
  removeItem: (productId: number) => void
  updateQty: (productId: number, qty: number) => void
  clearCart: () => void
  totalItems: number
}

const STORAGE_KEY = 'music_shop_cart'

const CartContext = createContext<CartCtx | null>(null)

export function CartProvider({ children }: { children: ReactNode }) {
  const [cart, setCart] = useState<CartMap>(() => {
    try {
      return JSON.parse(localStorage.getItem(STORAGE_KEY) ?? '{}')
    } catch {
      return {}
    }
  })

  useEffect(() => {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(cart))
  }, [cart])

  const addItem = (product: Product, qty = 1) =>
    setCart(prev => ({ ...prev, [product.id]: (prev[product.id] ?? 0) + qty }))

  const removeItem = (productId: number) =>
    setCart(prev => {
      const next = { ...prev }
      delete next[productId]
      return next
    })

  const updateQty = (productId: number, qty: number) => {
    if (qty <= 0) { removeItem(productId); return }
    setCart(prev => ({ ...prev, [productId]: qty }))
  }

  const clearCart = () => setCart({})

  const totalItems = Object.values(cart).reduce((s, q) => s + q, 0)

  return (
    <CartContext.Provider value={{ cart, addItem, removeItem, updateQty, clearCart, totalItems }}>
      {children}
    </CartContext.Provider>
  )
}

export function useCart() {
  const ctx = useContext(CartContext)
  if (!ctx) throw new Error('useCart must be used inside CartProvider')
  return ctx
}
