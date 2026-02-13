# ml/trainer.py
from ml.dataset import build_dataset
from ml.model import create_model

MIN_MATCHES = 80  # Nombre minimal de matchs pour entraîner le modèle

def train_ml(history):
    """
    Entraîne le modèle ML si assez de données.
    Retourne le modèle entraîné ou None si historique insuffisant.
    """
    if len(history) < MIN_MATCHES:
        print(f"[ML] Historique insuffisant ({len(history)} < {MIN_MATCHES})")
        return None

    X, y = build_dataset(history)
    model = create_model()
    model.fit(X, y)

    print(f"[ML] Modèle entraîné sur {len(history)} matchs")
    return model
