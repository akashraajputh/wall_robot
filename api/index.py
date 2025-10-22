# Vercel serverless function - simplified version
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
import json
import time
from typing import List, Dict, Any

app = FastAPI(
    title="Autonomous Wall-Finishing Robot Control System",
    description="Intelligent path planning and coverage optimization for autonomous wall-finishing robots",
    version="1.0.0"
)

# Simple in-memory storage for serverless
trajectory_storage = {}
trajectory_counter = 0

def generate_simple_path(wall_w, wall_h, step=0.1):
    """Simple path generation algorithm"""
    path = []
    for y in range(0, int(wall_h/step) + 1):
        for x in range(0, int(wall_w/step) + 1):
            path.append((round(x * step, 2), round(y * step, 2)))
    return path

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Autonomous Wall-Finishing Robot Control System",
        "status": "running",
        "version": "1.0.0",
        "endpoints": {
            "generate_trajectory": "POST /generate_trajectory",
            "get_trajectory": "GET /trajectory/{id}",
            "list_trajectories": "GET /trajectories",
            "health": "GET /health"
        }
    }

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
        path = generate_simple_path(wall_width, wall_height, step)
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
            "coverage_percentage": 100.0,
            "created_at": time.time()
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
    return {
        "status": "healthy", 
        "trajectories": len(trajectory_storage),
        "uptime": "running"
    }

# Export for Vercel
handler = app