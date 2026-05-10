# main.py
from fastapi import FastAPI
from .routes import transmission_line

app = FastAPI(title="Power Transmission Monitor API")

app.include_router(transmission_line.router)

# Health check
@app.get("/health")
async def health_check():
    return {"status": "ok"}
