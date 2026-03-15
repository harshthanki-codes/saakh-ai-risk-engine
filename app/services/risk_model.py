import pandas as pd
from sklearn.linear_model import LogisticRegression

class CreditRiskModel:
    def __init__(self):
        self.model = LogisticRegression(max_iter=500)
        self._train()

    def _train(self):
        df = pd.read_csv("data/transactions_clean.csv")

        X = df[
            ["transaction_amount", "delay_days", "transaction_frequency"]
        ]

        # Using fraud signal as a proxy risk indicator
        y = df["is_fraud"]

        self.model.fit(X, y)

    def predict_risk(self, features: list) -> float:
        probability = self.model.predict_proba([features])[0][1]
        return round(probability * 100, 2)
