 
# 🤖 Autonomous Wall‑Finishing Robot Control System

FastAPI service for intelligent wall coverage path planning with obstacle avoidance, SQLite persistence, and a simple web UI.

## Quick start

### 1) Create a virtual environment
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
```

### 2) Install dependencies
```bash
# Uses the same deps as the tests (FastAPI, Uvicorn, etc.)
pip install -r tests/requirements.txt
```

### 3) Run the API server
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

- Web UI: http://localhost:8000
- Swagger docs: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

A SQLite database (`robot.db`) will be created in the repo root on first use.

## Usage examples

Generate a trajectory:
```bash
curl -X POST "http://localhost:8000/generate_trajectory" \
     -H "Content-Type: application/json" \
     -d '{
       "wall_width": 5.0,
       "wall_height": 5.0,
       "step": 0.1,
       "obstacles": []
     }'
```

Fetch a trajectory by id (example: 1):
```bash
curl "http://localhost:8000/trajectory/1"
```

System statistics:
```bash
curl "http://localhost:8000/trajectories/stats"
```

## API endpoints
- `POST /generate_trajectory` — Generate intelligent coverage path
- `GET /trajectory/{id}` — Retrieve a specific trajectory
- `GET /trajectories` — List trajectories with optional filters
- `GET /trajectories/stats` — Aggregate statistics
- `GET /trajectories/performance` — Filter by processing time

## Project structure
```
app/
├── main.py          # FastAPI app, routing, caching, logging
├── db.py            # SQLite access with a small connection pool
├── planner.py       # Zigzag coverage path algorithm with obstacle avoidance
├── models.py        # Pydantic request/response models
└── static/          # Simple demo UI (served at /)
```

## Running tests
```bash
pytest -v tests/test_api.py
```

---
Built with ❤️ using FastAPI and SQLite.
