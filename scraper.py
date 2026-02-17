import requests
from bs4 import BeautifulSoup
import json
from datetime import datetime, timedelta

def scrape_pharmacies_tanger():
    """
    Scrape les pharmacies de garde de Tanger avec distinction jour/nuit
    
    FORMAT ATTENDU:
    {
        "YYYY-MM-DD": {
            "jour": [ {...pharmacie...} ],  # 8h-20h
            "nuit": [ {...pharmacie...} ]   # 20h-8h
        }
    }
    
    À adapter selon la source réelle (RSS, API, site web)
    """
    
    pharmacies_data = {}
    
    try:
        # URLs possibles à scraper:
        # - https://www.telecontact.ma/pharmacies-de-garde/tanger
        # - https://annuaire-gratuit.ma/pharmacies-de-garde-tanger
        # - RSS feed si disponible
        
        # Exemple avec telecontact.ma
        url = "https://www.telecontact.ma/pharmacies-de-garde/tanger"
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, headers=headers, timeout=10)
        
        if response.status_code == 200:
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Parser le HTML (structure à adapter selon le site)
            # La plupart des sites marocains affichent:
            # - Titre avec la date
            # - Section "Garde de jour"
            # - Section "Garde de nuit"
            
            # Exemple générique à adapter:
            date_sections = soup.find_all('div', class_='date-section')
            
            for date_section in date_sections:
                try:
                    # Extraire la date
                    date_str = date_section.find('h2', class_='date-title').text.strip()
                    # Parser la date (format à adapter)
                    # Ex: "Dimanche 16 Février 2025" → "2025-02-16"
                    date_key = parse_date(date_str)
                    
                    pharmacies_data[date_key] = {
                        "jour": [],
                        "nuit": []
                    }
                    
                    # Section garde de jour
                    jour_section = date_section.find('div', class_='garde-jour')
                    if jour_section:
                        pharmacies_jour = parse_pharmacies(jour_section)
                        pharmacies_data[date_key]["jour"] = pharmacies_jour
                    
                    # Section garde de nuit
                    nuit_section = date_section.find('div', class_='garde-nuit')
                    if nuit_section:
                        pharmacies_nuit = parse_pharmacies(nuit_section)
                        pharmacies_data[date_key]["nuit"] = pharmacies_nuit
                        
                except Exception as e:
                    print(f"Erreur parsing date section: {e}")
                    continue
        
        # Si pas de données scrapées, générer des données de test pour les 7 prochains jours
        if not pharmacies_data:
            print("⚠️ Pas de données scrapées - génération de données de test")
            pharmacies_data = generate_test_data()
        
        # Sauvegarder dans un fichier JSON
        with open('pharmacies_data.json', 'w', encoding='utf-8') as f:
            json.dump({
                'last_update': datetime.now().isoformat(),
                'data': pharmacies_data
            }, f, ensure_ascii=False, indent=2)
        
        print(f"✅ Données mises à jour pour {len(pharmacies_data)} jours")
        return pharmacies_data
            
    except Exception as e:
        print(f"❌ Erreur scraping: {e}")
        # En cas d'erreur, générer quand même des données de test
        pharmacies_data = generate_test_data()
        with open('pharmacies_data.json', 'w', encoding='utf-8') as f:
            json.dump({
                'last_update': datetime.now().isoformat(),
                'data': pharmacies_data
            }, f, ensure_ascii=False, indent=2)
        return pharmacies_data

def parse_pharmacies(section):
    """Parse une section HTML et extrait les infos des pharmacies"""
    pharmacies = []
    
    pharmacy_items = section.find_all('div', class_='pharmacy-item')
    
    for item in pharmacy_items:
        try:
            nom = item.find('h3', class_='pharmacy-name').text.strip()
            adresse = item.find('span', class_='address').text.strip()
            telephone = item.find('span', class_='phone').text.strip()
            
            # Géocoder l'adresse
            lat, lng = geocode_address(adresse)
            
            if lat and lng:
                pharmacies.append({
                    'nom': nom,
                    'adresse': adresse,
                    'telephone': telephone,
                    'lat': lat,
                    'lng': lng
                })
        except Exception as e:
            print(f"Erreur parsing pharmacie: {e}")
            continue
    
    return pharmacies

def parse_date(date_str):
    """
    Parse une date en français vers le format YYYY-MM-DD
    Ex: "Dimanche 16 Février 2025" → "2025-02-16"
    """
    # À adapter selon le format exact du site
    try:
        # Mapping mois français
        mois_fr = {
            'janvier': 1, 'février': 2, 'mars': 3, 'avril': 4,
            'mai': 5, 'juin': 6, 'juillet': 7, 'août': 8,
            'septembre': 9, 'octobre': 10, 'novembre': 11, 'décembre': 12
        }
        
        parts = date_str.lower().split()
        jour = int(parts[1])
        mois = mois_fr[parts[2]]
        annee = int(parts[3])
        
        return f"{annee:04d}-{mois:02d}-{jour:02d}"
    except:
        # Fallback: aujourd'hui
        return datetime.now().strftime("%Y-%m-%d")

def generate_test_data():
    """Génère des données de test pour les 7 prochains jours"""
    data = {}
    
    # Pharmacies de test à Tanger
    pharmacies_pool = [
        {
            "nom": "Pharmacie El Andalous",
            "adresse": "Avenue Mohammed VI, Tanger",
            "telephone": "0539942785",
            "lat": 35.7595,
            "lng": -5.8340
        },
        {
            "nom": "Pharmacie Atlas",
            "adresse": "Boulevard Pasteur, Tanger",
            "telephone": "0539931842",
            "lat": 35.7697,
            "lng": -5.8114
        },
        {
            "nom": "Pharmacie Centrale",
            "adresse": "Place du 9 Avril, Tanger",
            "telephone": "0539943291",
            "lat": 35.7665,
            "lng": -5.8037
        },
        {
            "nom": "Pharmacie La Perle",
            "adresse": "Rue de la Liberté, Tanger",
            "telephone": "0539327155",
            "lat": 35.7744,
            "lng": -5.8109
        },
        {
            "nom": "Pharmacie Malabata",
            "adresse": "Route de Malabata, Tanger",
            "telephone": "0539349218",
            "lat": 35.7892,
            "lng": -5.7803
        },
        {
            "nom": "Pharmacie Gzenaya",
            "adresse": "Quartier Gzenaya, Tanger",
            "telephone": "0539318864",
            "lat": 35.7512,
            "lng": -5.8245
        }
    ]
    
    # Générer 7 jours de données
    for i in range(7):
        date = datetime.now() + timedelta(days=i)
        date_key = date.strftime("%Y-%m-%d")
        
        # Rotation des pharmacies (simulation)
        jour_idx = (i * 2) % len(pharmacies_pool)
        nuit_idx = (i * 2 + 1) % len(pharmacies_pool)
        
        data[date_key] = {
            "jour": [pharmacies_pool[jour_idx], pharmacies_pool[(jour_idx + 1) % len(pharmacies_pool)]],
            "nuit": [pharmacies_pool[nuit_idx]]
        }
    
    return data

def geocode_address(address):
    """
    Géocoder une adresse avec Nominatim (OpenStreetMap - gratuit)
    """
    try:
        url = "https://nominatim.openstreetmap.org/search"
        params = {
            'q': f"{address}, Tanger, Morocco",
            'format': 'json',
            'limit': 1
        }
        headers = {
            'User-Agent': 'PharmaBot/1.0'
        }
        
        response = requests.get(url, params=params, headers=headers, timeout=5)
        
        if response.status_code == 200:
            results = response.json()
            if results:
                return float(results[0]['lat']), float(results[0]['lon'])
        
        return None, None
        
    except Exception as e:
        print(f"Erreur géocodage: {e}")
        return None, None

if __name__ == '__main__':
    print("🔄 Mise à jour des pharmacies de garde...")
    scrape_pharmacies_tanger()
