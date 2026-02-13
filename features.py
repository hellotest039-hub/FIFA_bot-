# ml/features.py

def extract_features(match):
    """
    Transforme un match FIFA en features ML légères et robustes.
    Chaque feature est simple mais pertinente pour la prédiction.
    """
    return [
        match.get("rating_diff", 0),        # Différence attaque/défense
        match.get("draw_rate", 0.33),      # Taux de match nul récent
        match.get("volatility", 0.5),      # Instabilité RNG FIFA
        match.get("late_goal_freq", 0.1),  # Fréquence de buts après 85'
        match.get("momentum_score", 0.5)   # Pression / momentum actuel
    ]
