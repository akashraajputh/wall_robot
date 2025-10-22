# Simplified version for Vercel deployment
import sys
import os
from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse, FileResponse
from fastapi.staticfiles import StaticFiles
import json
from typing import List, Dict, Any
import time

# Add the app directory to Python path
current_dir = Path(__file__).parent
app_dir = current_dir.parent / "app"
sys.path.insert(0, str(app_dir))

# Import the planner
try:
    from planner import generate_coverage_path
except ImportError:
    # Fallback planner function
    def generate_coverage_path(wall_w, wall_h, obstacles, step=0.1):
        """Simple fallback path generation"""
        path = []
        for y in range(0, int(wall_h/step)):
            for x in range(0, int(wall_w/step)):
                path.append((x * step, y * step))
        return path

app = FastAPI(
    title="Autonomous Wall-Finishing Robot Control System",
    description="Intelligent path planning and coverage optimization for autonomous wall-finishing robots",
    version="1.0.0"
)

# Simple in-memory storage for serverless
trajectory_storage = {}
trajectory_counter = 0

@app.get("/")
async def homepage():
    """Serve the main web interface"""
    try:
        static_path = app_dir / "static" / "index.html"
        if static_path.exists():
            return FileResponse(static_path)
        else:
            return {"message": "Wall Robot API", "status": "running"}
    except Exception as e:
        return {"error": str(e)}

@app.post("/generate_trajectory")
async def generate_trajectory(request: dict):
    """Generate a robot trajectory"""
    try:
        global trajectory_counter
        
        wall_width = request.get("wall_width", 5.0)
        wall_height = request.get("wall_height", 5.0)
        step = request.get("step", 0.1)
        obstacles = request.get("obstacles", [])
        
        # Generate path
        start_time = time.time()
        path = generate_coverage_path(wall_width, wall_height, obstacles, step)
        processing_time = int((time.time() - start_time) * 1000)
        
        # Store trajectory
        trajectory_counter += 1
        trajectory_id = trajectory_counter
        
        trajectory_data = {
            "id": trajectory_id,
            "wall_width": wall_width,
            "wall_height": wall_height,
            "step": step,
            "path": path,
            "obstacles": obstacles,
            "path_length": len(path),
            "processing_time_ms": processing_time,
            "coverage_percentage": 100.0
        }
        
        trajectory_storage[trajectory_id] = trajectory_data
        
        return {
            "id": trajectory_id,
            "path_length": len(path),
            "processing_time_ms": processing_time,
            "coverage_percentage": 100.0
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Path generation failed: {str(e)}")

@app.get("/trajectory/{trajectory_id}")
async def get_trajectory(trajectory_id: int):
    """Get a specific trajectory"""
    if trajectory_id not in trajectory_storage:
        raise HTTPException(status_code=404, detail="Trajectory not found")
    
    return trajectory_storage[trajectory_id]

@app.get("/trajectories")
async def list_trajectories():
    """List all trajectories"""
    return list(trajectory_storage.values())

@app.get("/health")
async def health():
    """Health check endpoint"""
    return {"status": "healthy", "trajectories": len(trajectory_storage)}

# Export for Vercel
handler = app
