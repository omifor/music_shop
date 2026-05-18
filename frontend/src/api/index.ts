import { http } from './client'
import type { Category, Product, ProductList, User, Wallet } from '../types'

// Auth
export const registerUser = (username: string, email: string, password: string) =>
  http.post<User>('/user', { username, email, password })

export const getMe = () => http.get<User>('/user/me')

// Categories
export const getCategories = () => http.get<Category[]>('/categories/')

// Products
export const getProducts = () => http.get<ProductList>('/products/')

export const getProductsByCategory = (categoryId: number) =>
  http.get<ProductList>(`/products/category/${categoryId}`)

export const searchProducts = (q: string) =>
  http.get<ProductList>(`/products/search?q=${encodeURIComponent(q)}`)

export const getProduct = (id: number) => http.get<Product>(`/products/${id}`)

// Wallet
export const getWallet = () => http.get<Wallet>('/wallet')

export const deposit = (amount: number) =>
  http.post<Wallet>('/wallet/deposit', { amount })

export const withdraw = (amount: number) =>
  http.post<Wallet>('/wallet/withdraw', { amount })
