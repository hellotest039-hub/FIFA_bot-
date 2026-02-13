# ml/model.py
from sklearn.linear_model import LogisticRegression

def create_model():
    """
    Crée un modèle Logistic Regression léger et régularisé.
    Multi-class auto, régularisation C=0.5 pour limiter surapprentissage.
    """
    return LogisticRegression(
        multi_class="auto",
        max_iter=300,
        C=0.5,            # régularisation forte
        solver="lbfgs"
    )
