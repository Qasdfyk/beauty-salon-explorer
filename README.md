# Warsaw Beauty Salon Explorer

A full-stack application for discovering and managing beauty salons and hairdressers in Warsaw, Poland. Built as a 10-stage recruitment project to demonstrate full-stack development skills.

## Technology Stack

### Backend
- **Python 3.12+**
- **FastAPI**: High-performance API framework
- **SQLAlchemy & SQLite**: ORM and local database
- **Pydantic**: Data validation and serialization

### Frontend
- **React 18**
- **Vite**: Next-generation frontend tooling
- **React Router**: Client-side routing
- **Vanilla CSS**: Custom premium styling without CSS frameworks

## Features
- **Data Collection**: Seeded with real data from OpenStreetMap (Overpass API).
- **Listing & Filtering**: View all salons in Warsaw with real-time district filtering.
- **Detail View**: Dedicated routing for individual salon pages.
- **Edit Mode**: Interactive inline editing for updating salon information.

## Getting Started

### Prerequisites
- Python 3.12+
- Node.js (v18 or higher) and npm

### 1. Backend Setup
Navigate to the root directory and activate the virtual environment:
```bash
.\venv\Scripts\activate
```
Install dependencies (if not already installed):
```bash
cd backend
pip install -r requirements.txt
```
Run the FastAPI server:
```bash
python main.py
```
*The backend will start at `http://127.0.0.1:8000` (Swagger UI at `/docs`).*

### 2. Frontend Setup
Open a new terminal and navigate to the frontend directory:
```bash
cd frontend
npm install
```
Start the Vite development server:
```bash
npm run dev
```
*The frontend will start at `http://localhost:5173` (or similar).*

## Future Improvements
- **Authentication & Authorization**: Protect the `PUT` endpoints so only admins can edit salons.
- **Pagination**: Implement pagination on the backend for the `GET /api/salons` endpoint to handle thousands of records.
- **Advanced Filtering**: Add filtering by price range and minimum rating.
- **Database Migration**: Move from SQLite to PostgreSQL for production environments and use Alembic for schema migrations.
- **Dockerization**: Containerize both backend and frontend for easier deployment.
