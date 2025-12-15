# Ekleipsis-Sims
# STEM Racing Aero-Optimiser (Pin)

This is a production-ready application that generates STEM Racing (F1 in Schools) car geometries, optimizes them using Bayesian Optimization, and renders them in 3D.

## Architecture
- **Frontend:** HTML5 + Three.js (No build step required)
- **API:** FastAPI (Python)
- **Task Queue:** Celery + Redis
- **CAD Kernel:** CadQuery
- **Optimization:** Optuna

## How to Run

1. **Install Docker Desktop**.
2. Run the application:
   ```bash
   docker-compose up --build