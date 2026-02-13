# utils/match_selector.py
from ml.features import extract_features
from ml.predictor import ml_predict

def market_score(market, match, ml_model):
    """
    Calcule un score de fiabilité pour un marché donné.
    Score = max prob ML * importance * (1 - volatility)
    """
    features = extract_features(match)
    preds, probs = ml_predict(ml_model, features, market)
    score = max(probs) * match.get("importance", 0.5) * (1 - match.get("volatility", 0.5))
    return score, preds

def select_best_markets(match, ml_model):
    """
    Retourne les 3 marchés les plus fiables pour un match :
      - Top marché
      - 2 alternatives
    """
    scored_markets = []
    for m in match["markets"]:
        score, preds = market_score(m, match, ml_model)
        scored_markets.append({"market": m, "score": score, "predictions": preds})

    scored_markets.sort(key=lambda x: x["score"], reverse=True)
    return scored_markets[:3]
