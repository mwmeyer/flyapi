from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse, FileResponse
import json
import os
from pathlib import Path

# Get the directory of the current file
CURRENT_DIR = Path(__file__).parent
ROOT_DIR = CURRENT_DIR.parent
DATA_DIR = ROOT_DIR / "data"
UI_DIR = ROOT_DIR / "ui"

app = FastAPI(title="Dashboard API", description="A simple API with dashboard")

# Mount static files (for any CSS, JS, images)
app.mount("/static", StaticFiles(directory=UI_DIR), name="static")

def load_data():
    """Load data from JSON file"""
    try:
        with open(DATA_DIR / "db.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        raise HTTPException(status_code=404, detail="Data file not found")
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Invalid JSON data")

@app.get("/", response_class=HTMLResponse)
def dashboard():
    """Serve the dashboard HTML"""
    try:
        with open(UI_DIR / "dashboard.html", "r") as f:
            return HTMLResponse(content=f.read(), status_code=200)
    except FileNotFoundError:
        return HTMLResponse(content="<h1>Dashboard not found</h1>", status_code=404)

@app.get("/api/data")
def get_all_data():
    """Get all data from the JSON file"""
    return load_data()

@app.get("/api/airplanes")
def get_airplanes():
    """Get all airplanes"""
    data = load_data()
    return data.get("airplanes", [])

@app.get("/api/airplanes/{airplane_id}")
def get_airplane(airplane_id: int):
    """Get a specific airplane by ID"""
    data = load_data()
    airplanes = data.get("airplanes", [])
    airplane = next((a for a in airplanes if a["id"] == airplane_id), None)
    if not airplane:
        raise HTTPException(status_code=404, detail="Airplane not found")
    return airplane
