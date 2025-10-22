# Vercel serverless function entry point
import sys
import os

# Add the app directory to Python path
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'app'))

from app.main import app

# Export the FastAPI app for Vercel
handler = app
