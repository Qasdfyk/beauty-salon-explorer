from database import SessionLocal
from models import Salon

def show_all():
    db = SessionLocal()
    salons = db.query(Salon).all()
    
    print(f"Znaleziono {len(salons)} salonów w bazie:\n")
    for s in salons:
        print(f"[{s.id}] {s.name} | Dzielnica: {s.district} | Uslugi: {s.services} | Ocena: {s.rating} | Cena: {s.price_range}".encode('utf-8', 'ignore').decode('utf-8'))
        
    db.close()

if __name__ == "__main__":
    show_all()
