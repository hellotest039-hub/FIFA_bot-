from ml.dataset import build_dataset
from ml.model import create_model

MIN_MATCHES = 80

def train_model(history=[]):
    if len(history) < MIN_MATCHES:
        return None
    X, y = build_dataset(history)
    model = create_model()
    model.fit(X, y)
    return model
