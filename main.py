# main.py

from scraper.xbet_scraper import fetch_xbet_fifa_matches
from scraper.normalizer import normalize_xbet
from ml.trainer import train_ml
from utils.match_selector import select_best_markets
from utils.bankroll import calculate_bet
import time

# --- CONFIGURATION ---
bankroll = 1000          # bankroll initiale
history = []             # historique ML (à connecter à base de données ou fichier)
SCRAPE_INTERVAL = 600    # secondes entre chaque scrape (10 min)

# --- ENTRAÎNEMENT ML ---
ml_model = train_ml(history)
if ml_model is None:
    print("Pas assez de données pour entraîner le ML. Attendez d'avoir plus de matchs.")
    exit()

print("ML entraîné, bot prêt à analyser les matchs FIFA...")

# --- BOUCLE PRINCIPALE ---
while True:
    try:
        # 1️⃣ Scraper et normaliser les matchs FIFA 1XBET
        raw_matches = fetch_xbet_fifa_matches()
        matches = [normalize_xbet(m) for m in raw_matches]

        if not matches:
            print("Aucun match récupéré, nouvelle tentative dans 10 min.")
        else:
            for match in matches:
                # 2️⃣ Sélection du top marché + 2 alternatives
                top_markets = select_best_markets(match, ml_model)
                
                print(f"\n⚽ Match : {match['teams'][0]} vs {match['teams'][1]}")

                for i, m in enumerate(top_markets):
                    # 3️⃣ Prédiction ML
                    pred = m["predictions"][0]
                    odds = m["market"]["odds"].get(pred, None)
                    if odds is None:
                        odds = list(m["market"]["odds"].values())[0]  # fallback

                    # 4️⃣ Calcul mise (Kelly simplifié)
                    bet = calculate_bet(bankroll, 0.5, odds)  # 0.5 = confiance moyenne

                    label = "Top marché" if i == 0 else f"Alternative {i}"
                    print(f"{label} : {m['market']['name']} | Prediction: {pred} | Odds: {odds} | Bet: {bet}")

        print("\n⏳ Attente avant la prochaine analyse...\n")
        time.sleep(SCRAPE_INTERVAL)

    except KeyboardInterrupt:
        print("Bot arrêté par l'utilisateur.")
        break
    except Exception as e:
        print(f"Erreur détectée : {e}. Nouvelle tentative dans 10 min.")
        time.sleep(SCRAPE_INTERVAL)
