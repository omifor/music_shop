export interface User {
  id: number
  username: string
  email: string
}

export interface Category {
  id: number
  name: string
  slug: string
}

export interface Product {
  id: number
  name: string
  description: string | null
  price: number
  category_id: number
  image_url: string | null
  created_at: string
  category: Category
}

export interface ProductList {
  products: Product[]
  total: number
}

export interface Wallet {
  id: number
  user_id: number
  balance: number
}

export interface CartItem {
  product_id: number
  name: string
  price: number
  quantity: number
  subtotal: number
  image_url: string | null
}
