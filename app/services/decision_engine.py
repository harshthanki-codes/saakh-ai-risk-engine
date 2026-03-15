class DecisionEngine:
    def make_decision(self, risk_score: float, fraud_status: str) -> str:
        if fraud_status == "FRAUD":
            return "BLOCK"
        if risk_score > 70:
            return "BLOCK"
        if risk_score > 40:
            return "REVIEW"
        return "ALLOW"
