import { useState, useEffect } from 'react'
import { Link } from 'react-router-dom'

const DISTRICTS = [
  "All", "Śródmieście", "Mokotów", "Wola", "Żoliborz", 
  "Praga-Południe", "Praga-Północ", "Ochota", "Ursynów", "Bielany", "Bemowo"
]

export default function SalonList() {
  const [salons, setSalons] = useState([])
  const [district, setDistrict] = useState('All')
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  useEffect(() => {
    setLoading(true)
    let url = 'http://127.0.0.1:8000/api/salons'
    if (district !== 'All') {
      url += `?district=${encodeURIComponent(district)}`
    }

    fetch(url)
      .then(res => {
        if (!res.ok) throw new Error('Network response was not ok')
        return res.json()
      })
      .then(data => {
        setSalons(data)
        setLoading(false)
      })
      .catch(err => {
        setError(err.message)
        setLoading(false)
      })
  }, [district])

  return (
    <div>
      <div className="filter-section">
        <select 
          className="filter-select"
          value={district} 
          onChange={e => setDistrict(e.target.value)}
        >
          {DISTRICTS.map(d => (
            <option key={d} value={d}>
              {d === 'All' ? 'Wszystkie dzielnice' : d}
            </option>
          ))}
        </select>
      </div>

      {loading && <div className="loading">Loading salons...</div>}
      {error && <div className="error">Error: {error}</div>}

      {!loading && !error && (
        <div className="salon-grid">
          {salons.map(salon => (
            <Link to={`/salon/${salon.id}`} key={salon.id} className="salon-card">
              <h2>{salon.name}</h2>
              <p>{salon.district}</p>
              <div className="card-footer">
                <span className="rating">★ {salon.rating}</span>
                <span className="price">{salon.price_range}</span>
              </div>
            </Link>
          ))}
        </div>
      )}
    </div>
  )
}
