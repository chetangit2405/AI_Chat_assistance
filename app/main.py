from fastapi import FastAPI
from app.api.chat import router

app = FastAPI(
    title="AI Chat API",
    version="1.0.0"
)

app.include_router(router)

@app.get("/")
def home():
    return {
        "message": "FastAPI Chat API is running"
    }