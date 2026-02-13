# utils/bankroll.py

def calculate_bet(bankroll, confidence, odds):
    """
    Calcul de la mise (Kelly simplifié)
    bankroll : capital disponible
    confidence : confiance ML / consensus (0 à 1)
    odds : cote du marché
    """
    if odds <= 1:
        return 0
    return round(bankroll * confidence * (odds-1) / (odds-1), 2)
