import requests
import time
import random
import threading

BASE_URL = "http://localhost:8000/api/v1"

def simulate_traffic():
    endpoints = [
        "/health",
        "/data",
        "/error"
    ]
    
    print(f"Démarrage de la simulation de trafic vers {BASE_URL}...")
    
    while True:
        endpoint = random.choice(endpoints)
        url = f"{BASE_URL}{endpoint}"
        
        try:
            response = requests.get(url)
            print(f"GET {url} - Status: {response.status_code}")
        except Exception as e:
            print(f"Error accessing {url}: {e}")
            
        time.sleep(random.uniform(0.5, 2.0))

if __name__ == "__main__":
    # Lancer plusieurs threads pour simuler plus de charge
    threads = []
    for _ in range(3):
        t = threading.Thread(target=simulate_traffic)
        t.daemon = True
        t.start()
        threads.append(t)
        
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("Arrêt de la simulation.")
