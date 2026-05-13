import { Link, useNavigate } from 'react-router-dom'
import { useAuth } from '../context/AuthContext'
import { useCart } from '../context/CartContext'

export default function Header() {
  const { user, logout } = useAuth()
  const { totalItems } = useCart()
  const navigate = useNavigate()

  const handleLogout = () => {
    logout()
    navigate('/login')
  }

  return (
    <header className="header">
      <Link to="/catalog" className="logo">🎵 Music Shop</Link>

      <nav className="nav">
        <Link to="/catalog">Каталог</Link>
        {user && <Link to="/wallet">Кошелёк</Link>}
      </nav>

      <div className="header-actions">
        <Link to="/cart" className="cart-btn">
          🛒
          {totalItems > 0 && <span className="cart-badge">{totalItems}</span>}
        </Link>

        {user ? (
          <div className="user-menu">
            <span className="user-name">{user.username}</span>
            <button className="btn btn-ghost" onClick={handleLogout}>Выйти</button>
          </div>
        ) : (
          <Link to="/login" className="btn btn-primary">Войти</Link>
        )}
      </div>
    </header>
  )
}
