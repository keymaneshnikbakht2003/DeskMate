
from fastapi import FastAPI

app = FastAPI(
    title="DeskMate API",
    description="AI-powered virtual receptionist",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Welcome to DeskMate!",
        "status": "Running"
    }

@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
