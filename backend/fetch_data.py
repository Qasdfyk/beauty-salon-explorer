import requests
import random
from database import engine, Base, SessionLocal
from models import Salon

def fetch_salons():
    Base.metadata.create_all(bind=engine)
    
    overpass_url = "http://overpass-api.de/api/interpreter"
    overpass_query = """
    [out:json];
    area[name="Warszawa"]->.searchArea;
    (
      node["shop"="beauty"](area.searchArea);
      node["shop"="hairdresser"](area.searchArea);
    );
    out center;
    """
    headers = {
        'User-Agent': 'WarsawBeautySalonExplorer/1.0'
    }
    response = requests.post(overpass_url, data={'data': overpass_query}, headers=headers)
    
    if response.status_code != 200:
        print(f"Error fetching data: {response.status_code}")
        return
        
    try:
        data = response.json()
    except Exception as e:
        print("Failed to decode JSON:", e)
        return
    
    db = SessionLocal()
    count = 0
    
    districts = ["Śródmieście", "Mokotów", "Wola", "Żoliborz", "Praga-Południe", "Praga-Północ", "Ochota", "Ursynów", "Bielany", "Bemowo"]
    services_list = ["Haircut", "Coloring", "Manicure", "Pedicure", "Massage", "Facial"]
    prices = ["$", "$$", "$$$"]
    
    for element in data.get('elements', []):
        tags = element.get('tags', {})
        name = tags.get('name')
        
        if name:
            street = tags.get('addr:street', '')
            housenumber = tags.get('addr:housenumber', '')
            address = f"{street} {housenumber}".strip()
            if not address:
                address = "Brak adresu"
            
            district = tags.get('addr:suburb', random.choice(districts))
            phone = tags.get('phone', "Brak telefonu")
            website = tags.get('website', "Brak strony")
            
            rating = round(random.uniform(3.0, 5.0), 1)
            services = ", ".join(random.sample(services_list, random.randint(1, 4)))
            price_range = random.choice(prices)
            
            salon = Salon(
                name=name,
                address=address,
                district=district,
                phone=phone,
                website=website,
                services=services,
                price_range=price_range,
                rating=rating
            )
            db.add(salon)
            count += 1
            if count >= 100:
                break
                
    db.commit()
    db.close()
    print(f"Zapisano {count} salonów do bazy danych.")

if __name__ == "__main__":
    fetch_salons()
