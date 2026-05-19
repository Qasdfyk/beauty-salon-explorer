import requests

def fetch_salons():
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
        print(response.text)
        return
        
    try:
        data = response.json()
    except Exception as e:
        print("Failed to decode JSON:", e)
        print(response.text)
        return
    
    count = 0
    for element in data.get('elements', []):
        tags = element.get('tags', {})
        name = tags.get('name')
        
        if name:
            street = tags.get('addr:street', '')
            housenumber = tags.get('addr:housenumber', '')
            address = f"{street} {housenumber}".strip()
            if not address:
                address = "Brak adresu"
                
            print(f"Nazwa: {name}, Adres: {address}")
            count += 1
            if count >= 5:
                break

if __name__ == "__main__":
    fetch_salons()
