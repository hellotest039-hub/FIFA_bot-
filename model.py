from sklearn.linear_model import LogisticRegression

def create_model():
    return LogisticRegression(
        multi_class="auto",
        max_iter=300,
        C=0.5,
        solver="lbfgs"
    )
