from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List, Optional

import models, schemas
from database import engine, get_db

# Create DB tables if they don't exist
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Warsaw Beauty Salon Explorer")

# CORS setup
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/api/salons", response_model=List[schemas.Salon])
def get_salons(district: Optional[str] = None, db: Session = Depends(get_db)):
    query = db.query(models.Salon)
    if district:
        query = query.filter(models.Salon.district == district)
    salons = query.all()
    return salons

@app.get("/api/salons/{id}", response_model=schemas.Salon)
def get_salon(id: int, db: Session = Depends(get_db)):
    salon = db.query(models.Salon).filter(models.Salon.id == id).first()
    if not salon:
        raise HTTPException(status_code=404, detail="Salon not found")
    return salon

@app.put("/api/salons/{id}", response_model=schemas.Salon)
def update_salon(id: int, salon_update: schemas.SalonUpdate, db: Session = Depends(get_db)):
    salon = db.query(models.Salon).filter(models.Salon.id == id).first()
    if not salon:
        raise HTTPException(status_code=404, detail="Salon not found")
    
    update_data = salon_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(salon, key, value)
    
    db.commit()
    db.refresh(salon)
    return salon

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
