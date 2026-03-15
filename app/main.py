from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Saakh AI Risk Engine",
    description="AI system for SME credit risk and fraud detection",
    version="1.0"
)

app.include_router(router)
