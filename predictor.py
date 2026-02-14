import numpy as np

def predict_matches(model, matches):
    predictions = []
    for match in matches:
        features = [
            match.get("rating_diff", 0),
            match.get("draw_rate", 0),
            match.get("volatility", 0),
            match.get("late_goal_freq", 0),
            match.get("momentum_score", 0),
        ]
        probs = model.predict_proba([features])[0]
        labels = ["1", "X", "2"]
        best = int(np.argmax(probs))
        confidence = min(probs[best]*100, 65)  # plafond 65%
        predictions.append({
            "match": match.get("teams", ""),
            "prediction": labels[best],
            "confidence": round(confidence, 2)
        })
    return predictions
