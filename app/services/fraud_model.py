import pandas as pd
from sklearn.ensemble import IsolationForest

class FraudDetectionModel:
    def __init__(self):
        self.model = IsolationForest(
            n_estimators=100,
            contamination=0.002,
            random_state=42
        )
        self._train()

    def _train(self):
        df = pd.read_csv("data/transactions_clean.csv")

        X = df[
            ["transaction_amount", "delay_days", "transaction_frequency"]
        ]

        self.model.fit(X)

    def detect(self, features: list) -> str:
        prediction = self.model.predict([features])
        return "FRAUD" if prediction[0] == -1 else "NORMAL"
