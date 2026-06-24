import requests

# Tus datos
SUPABASE_URL = "https://lffdzcgplotvcwafyxgno.supabase.co"
SUPABASE_KEY = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImxmZHpjZ3Bsb3R2Y3dhZnl4Z25vIiwicm9sZSI6InNlcnZpY2Vfcm9sZSIsImlhdCI6MTc4MjE4NTc2MywiZXhwIjoyMDk3NzYxNzYzfQ.NAQ-FJUCgxwQ8uyYhD50sxVxDJ6qurNcB6MHneX7gZo"
ODDS_API_KEY = "8ae408075bdb6f2d9b1c5c12f0f8a9cc"

def subir_datos():
    try:
        print("Conectando con The Odds API...")
        url_odds = f"https://api.the-odds-api.com/v4/sports/baseball_mlb/odds/?apiKey={ODDS_API_KEY}&regions=us&markets=h2h"
        res = requests.get(url_odds, timeout=15)
        res.raise_for_status() # Esto nos dirá si hubo error de conexión
        games = res.json()
        
        print("Enviando a Supabase...")
        url_db = f"{SUPABASE_URL}/rest/v1/mlb_predictions"
        headers = {
            "apikey": SUPABASE_KEY,
            "Authorization": f"Bearer {SUPABASE_KEY}",
            "Content-Type": "application/json",
            "Prefer": "return=representation"
        }
        
        # Solo enviamos el primer juego para probar
        datos = [{"game_date": games[0]['commence_time'], "home_team": games[0]['home_team'], "away_team": games[0]['away_team'], "recommended_pick": games[0]['home_team']}]
        
        r = requests.post(url_db, headers=headers, json=datos, timeout=15)
        if r.status_code in [200, 201]:
            print("✅ ¡Éxito total!")
        else:
            print(f"❌ Falló Supabase. Código: {r.status_code}")
            print(r.text)
            
    except Exception as e:
        print(f"❌ Error crítico: {e}")

if __name__ == "__main__":
    subir_datos()
