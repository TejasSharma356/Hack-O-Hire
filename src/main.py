from fastapi import FastAPI
from src.config.settings import settings

app = FastAPI(title=settings.APP_NAME, description="AI-powered Autonomous Cyber Incident Response System")

@app.get("/")
async def root():
    return {"message": "Welcome to SOC-AI", "status": "active"}

@app.get("/health")
async def health_check():
    return {
        "status": "ok", 
        "mode": "debug" if settings.DEBUG else "production",
        "db_url": settings.DB_URL
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.main:app", host="0.0.0.0", port=settings.API_PORT, reload=settings.DEBUG)
