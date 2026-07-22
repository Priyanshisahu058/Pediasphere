import os
import logging
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv

load_dotenv()

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s"
)

app = FastAPI(
    title="PediaSphere Decoupled AI & Analytics API",
    description="FastAPI Backend integrating Groq LPU API (sub-100ms latency), Firebase Auth/Firestore, and Matplotlib/Seaborn pandas analytics.",
    version="1.0.0"
)

# Enable CORS for browser access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

from fastapi.staticfiles import StaticFiles

# Import and include routers
from .routes import chat, health_records, analytics

app.include_router(chat.router)
app.include_router(health_records.router)
app.include_router(analytics.router)

# Mount static frontend directory
import os
parent_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
app.mount("/app", StaticFiles(directory=parent_dir, html=True), name="static")

@app.get("/")
async def root():
    return {
        "app": "PediaSphere Decoupled AI & Analytics System",
        "live_dashboard_url": "http://localhost:8000/app/dashboard.html",
        "live_chatbot_url": "http://localhost:8000/app/index.html",
        "api_docs": "http://localhost:8000/docs"
    }

@app.get("/health")
async def health():
    return {"status": "ok", "service": "PediaSphere FastAPI Backend"}
