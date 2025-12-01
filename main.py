from fastapi import FastAPI
from app.routes.email_routes import router as email_router

app = FastAPI(title="AI Email Writer - Kirti (Vertex AI Gemma)")

app.include_router(email_router)
