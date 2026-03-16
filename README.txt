# 🏦 Saakh AI Risk Engine

> Production-grade AI system for SME credit risk assessment and real-time fraud detection — built with FastAPI and Machine Learning.

![Python](https://img.shields.io/badge/Python-3.10-blue?style=for-the-badge&logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100-green?style=for-the-badge&logo=fastapi)
![ML](https://img.shields.io/badge/Machine%20Learning-Risk%20Engine-orange?style=for-the-badge)

---

## 🎯 What It Does

Saakh AI Risk Engine is a production-style REST API that:
- 🔍 Detects fraudulent financial transactions in real-time
- 📊 Assesses SME credit risk using behavioral transaction patterns
- ⚡ Serves risk scores via FastAPI endpoints
- 🧠 Combines fraud model + risk model through a unified decision engine

---

## 🏗️ Architecture
```
Client Request
      ↓
  FastAPI Router
      ↓
  Decision Engine
  /              \
Fraud Model    Risk Model
      \              /
    Final Risk Score
```

---

## ⚙️ Core Components

| File | Purpose |
|---|---|
| `main.py` | FastAPI app entry point |
| `app/api/routes.py` | API route definitions |
| `app/services/fraud_model.py` | Fraud detection ML model |
| `app/services/risk_model.py` | Credit risk scoring model |
| `app/services/decision_engine.py` | Unified risk decision logic |

---

## 🛠️ Tech Stack

| Tool | Purpose |
|---|---|
| Python | Core language |
| FastAPI | REST API framework |
| Pandas | Data processing |
| Scikit-learn | ML model training |
| Uvicorn | ASGI server |

---

## 🚀 Getting Started
```bash
# Clone the repository
git clone https://github.com/harshthanki-codes/saakh-ai-risk-engine.git
cd saakh-ai-risk-engine

# Install dependencies
pip install -r requirements.txt

# Run the API server
uvicorn main:app --reload
```

API will be live at: `http://localhost:8000`
Swagger docs at: `http://localhost:8000/docs`

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/risk/assess` | Assess SME credit risk |
| POST | `/fraud/detect` | Detect fraudulent transaction |
| GET | `/health` | API health check |

---

## 📊 Risk Features

| Feature | Description |
|---|---|
| `transaction_amount` | Payment amount |
| `is_fraud` | Fraud label (0/1) |
| `delay_days` | Estimated payment delay |
| `transaction_frequency` | SME behavior score |

---

## 👨‍💻 Author

**Harsh Thanki**
📧 harsh.h.thanki@gmail.com
🔗 [LinkedIn](https://linkedin.com/in/harsh-thanki-60ba41317)
🐙 [GitHub](https://github.com/harshthanki-codes)

---

> *"Risk is not just a number — it's a pattern."*
