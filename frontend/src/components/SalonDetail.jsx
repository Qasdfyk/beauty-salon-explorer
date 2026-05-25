import { useState, useEffect } from 'react'
import { useParams, useNavigate } from 'react-router-dom'

export default function SalonDetail() {
  const { id } = useParams()
  const navigate = useNavigate()
  const [salon, setSalon] = useState(null)
  const [isEditing, setIsEditing] = useState(false)
  const [formData, setFormData] = useState({})
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    fetch(`http://127.0.0.1:8000/api/salons/${id}`)
      .then(res => res.json())
      .then(data => {
        setSalon(data)
        setFormData(data)
        setLoading(false)
      })
  }, [id])

  const handleChange = (e) => {
    const { name, value } = e.target
    setFormData(prev => ({ ...prev, [name]: name === 'rating' ? parseFloat(value) : value }))
  }

  const handleSave = () => {
    fetch(`http://127.0.0.1:8000/api/salons/${id}`, {
      method: 'PUT',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(formData)
    })
      .then(res => res.json())
      .then(data => {
        setSalon(data)
        setIsEditing(false)
      })
  }

  if (loading) return <div className="loading">Loading...</div>
  if (!salon) return <div className="error">Salon not found</div>

  return (
    <div className="detail-container">
      <div className="detail-header">
        <div>
          <button className="btn btn-secondary" onClick={() => navigate('/')} style={{ marginBottom: '1rem' }}>
            &larr; Back
          </button>
          <h2>{isEditing ? 'Edit Salon' : salon.name}</h2>
        </div>
        {!isEditing && (
          <button className="btn btn-primary" onClick={() => setIsEditing(true)}>
            Edit
          </button>
        )}
      </div>

      <div className="detail-grid">
        {['name', 'district', 'address', 'phone', 'website', 'services', 'price_range', 'rating'].map(field => (
          <div key={field} className="detail-item">
            <span className="detail-label">{field.replace('_', ' ')}</span>
            {isEditing ? (
              <input
                className="form-input"
                name={field}
                type={field === 'rating' ? 'number' : 'text'}
                step={field === 'rating' ? '0.1' : undefined}
                value={formData[field] || ''}
                onChange={handleChange}
              />
            ) : (
              <span className="detail-value">{salon[field]}</span>
            )}
          </div>
        ))}
      </div>

      {isEditing && (
        <div className="actions">
          <button className="btn btn-secondary" onClick={() => {
            setIsEditing(false)
            setFormData(salon)
          }}>
            Cancel
          </button>
          <button className="btn btn-primary" onClick={handleSave}>
            Save Changes
          </button>
        </div>
      )}
    </div>
  )
}
