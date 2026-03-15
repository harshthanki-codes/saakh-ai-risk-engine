from fastapi import APIRouter
from app.services.fraud_model import FraudDetectionModel
from app.services.risk_model import CreditRiskModel
from app.services.decision_engine import DecisionEngine

router = APIRouter()

fraud_model = FraudDetectionModel()
risk_model = CreditRiskModel()
decision_engine = DecisionEngine()

@router.post("/evaluate")
def evaluate_transaction(payload: dict):
    features = [
        payload["transaction_amount"],
        payload["delay_days"],
        payload["transaction_frequency"],
    ]

    fraud_status = fraud_model.detect(features)
    risk_score = risk_model.predict_risk(features)
    decision = decision_engine.make_decision(risk_score, fraud_status)

    return {
        "fraud_status": fraud_status,
        "risk_score": risk_score,
        "decision": decision
    }
