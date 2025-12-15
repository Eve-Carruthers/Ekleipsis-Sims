import optuna
import os
from app.core.geometry import CarGenerator

def run_optimization_logic(n_trials: int, job_id: str):
    
    def objective(trial):
        # 1. Search Space (The "Genome")
        params = {
            'length': trial.suggest_float('length', 170.0, 210.0),
            'body_radius': trial.suggest_float('body_radius', 12.0, 18.0),
            'wing_span': trial.suggest_float('wing_span', 50.0, 80.0),
            'wing_angle': trial.suggest_float('wing_angle', 0.0, 25.0),
        }
        
        # 2. Physics Surrogate (Simplified for stability)
        # Minimize Drag, Maximize Downforce
        # Drag increases with angle and radius
        drag_penalty = (params['wing_angle'] * 0.1) + (params['body_radius'] * 0.2)
        # Downforce increases with angle
        downforce_bonus = (params['wing_angle'] * 0.15)
        
        # Objective: Minimize Lap Time
        estimated_lap_time = 1.00 + (drag_penalty * 0.01) - (downforce_bonus * 0.005)
        
        return estimated_lap_time

    # Run Optimization
    study = optuna.create_study(direction="minimize")
    study.optimize(objective, n_trials=n_trials)
    
    best_params = study.best_params
    best_time = study.best_value

    # Generate 3D Mesh for the Winner
    generator = CarGenerator()
    stl_filename = generator.generate_and_save(best_params, job_id)

    return {
        "lap_time": best_time,
        "parameters": best_params,
        "stl_filename": stl_filename,
        "download_url": f"/downloads/{stl_filename}"
    }