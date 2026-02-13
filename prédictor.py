# ml/predictor.py
import numpy as np

def ml_predict(model, features, market=None):
    """
    Prédit le résultat d'un match FIFA pour un marché donné.
    Retourne :
      - predictions : liste avec la prédiction principale ["1","X","2"]
      - probs : probabilités brutes pour chaque option
    Limite confiance à 65 %.
    """
    if model is None:
        return ["N/A"], [0.33, 0.33, 0.34]

    probs = model.predict_proba([features])[0]
    labels = ["1", "X", "2"]

    best = int(np.argmax(probs))
    confidence = min(probs[best] * 100, 65)  # Plafond confiance ML

    return [labels[best]], probs
