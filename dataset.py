# ml/dataset.py
from ml.features import extract_features

def build_dataset(history):
    """
    Transforme l'historique des matchs en X (features) et y (résultats) pour ML.
    """
    X, y = [], []
    for h in history:
        result = h.get("real_result")
        if result is None:
            continue

        X.append(extract_features(h))
        if result == "1":
            y.append(0)
        elif result == "X":
            y.append(1)
        else:
            y.append(2)  # "2"

    return X, y
