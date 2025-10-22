# Simple test endpoint for Vercel
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Autonomous Wall-Finishing Robot Control System", "status": "running"}

@app.get("/health")
async def health():
    return {"status": "healthy", "service": "wall-robot"}
