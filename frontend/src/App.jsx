import { Routes, Route } from 'react-router-dom'
import SalonList from './components/SalonList'
import SalonDetail from './components/SalonDetail'

function App() {
  return (
    <div className="app-container">
      <header className="app-header">
        <h1>Warsaw Beauty Salon Explorer</h1>
      </header>
      <main className="app-main">
        <Routes>
          <Route path="/" element={<SalonList />} />
          <Route path="/salon/:id" element={<SalonDetail />} />
        </Routes>
      </main>
    </div>
  )
}

export default App
