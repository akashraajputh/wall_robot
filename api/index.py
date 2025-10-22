# Vercel serverless function entry point
import sys
import os
from pathlib import Path

# Add the app directory to Python path
current_dir = Path(__file__).parent
app_dir = current_dir.parent / "app"
sys.path.insert(0, str(app_dir))

try:
    from main import app
    # Export the FastAPI app for Vercel
    handler = app
except ImportError as e:
    print(f"Import error: {e}")
    # Create a simple error handler
    from fastapi import FastAPI
    app = FastAPI()
    
    @app.get("/")
    async def error_handler():
        return {"error": "Failed to import main application", "details": str(e)}
    
    handler = app
