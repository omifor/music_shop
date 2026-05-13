import { useEffect, useState, FormEvent } from 'react'
import { useNavigate } from 'react-router-dom'
import { getWallet, deposit, withdraw } from '../api'
import { useAuth } from '../context/AuthContext'
import type { Wallet } from '../types'
import { ApiError } from '../api/client'

export default function WalletPage() {
  const { user } = useAuth()
  const navigate = useNavigate()
  const [wallet, setWallet] = useState<Wallet | null>(null)
  const [amount, setAmount] = useState('')
  const [msg, setMsg] = useState('')
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    if (!user) { navigate('/login'); return }
    getWallet()
      .then(setWallet)
      .catch(() => setMsg('Ошибка загрузки кошелька'))
      .finally(() => setLoading(false))
  }, [user])

  const act = async (action: 'deposit' | 'withdraw', e: FormEvent) => {
    e.preventDefault()
    const value = parseFloat(amount)
    if (!value || value <= 0) { setMsg('Введите сумму больше 0'); return }
    setMsg('')
    try {
      const updated = action === 'deposit' ? await deposit(value) : await withdraw(value)
      setWallet(updated)
      setAmount('')
      setMsg(action === 'deposit' ? `Пополнено на ${value} ₽` : `Снято ${value} ₽`)
    } catch (e) {
      if (e instanceof ApiError && e.status === 400) setMsg('Недостаточно средств')
      else setMsg('Ошибка операции')
    }
  }

  if (loading) return <p className="status-msg">Загрузка...</p>

  return (
    <div className="wallet-page">
      <h2>Кошелёк</h2>

      <div className="wallet-balance">
        <span className="balance-label">Баланс</span>
        <span className="balance-value">{wallet?.balance.toFixed(2) ?? '—'} ₽</span>
      </div>

      {msg && <p className={`checkout-msg ${msg.includes('Ошибка') || msg.includes('Недостаточно') ? 'error-msg' : 'success'}`}>{msg}</p>}

      <div className="wallet-forms">
        <form className="wallet-form" onSubmit={e => act('deposit', e)}>
          <h3>Пополнить</h3>
          <input
            type="number"
            min="0.01"
            step="0.01"
            placeholder="Сумма"
            value={amount}
            onChange={e => setAmount(e.target.value)}
          />
          <button type="submit" className="btn btn-primary">Пополнить</button>
        </form>

        <form className="wallet-form" onSubmit={e => act('withdraw', e)}>
          <h3>Снять</h3>
          <input
            type="number"
            min="0.01"
            step="0.01"
            placeholder="Сумма"
            value={amount}
            onChange={e => setAmount(e.target.value)}
          />
          <button type="submit" className="btn btn-secondary">Снять</button>
        </form>
      </div>
    </div>
  )
}
