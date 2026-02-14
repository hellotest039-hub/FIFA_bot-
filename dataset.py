from ml.features import extract_features

def build_dataset(history):
    X, y = [], []
    for h in history:
        if h.get("real_result") is None:
            continue
        X.append(extract_features(h))
        y.append(
            0 if h["real_result"] == "1" else
            1 if h["real_result"] == "X" else 2
        )
    return X, y
