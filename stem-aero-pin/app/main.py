from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from celery.result import AsyncResult
from app.tasks import optimize_car_task, celery_app
from app.schemas import OptimizationRequest
import os

app = FastAPI(title="STEM-Racing Aero Pin API", version="1.0.0")

# Mount shared data folder to allow downloads
data_folder = os.getenv("DATA_FOLDER", "/data")
if not os.path.exists(data_folder):
    os.makedirs(data_folder)

app.mount("/downloads", StaticFiles(directory=data_folder), name="downloads")

@app.get("/")
async def read_index():
    return FileResponse('app/index.html')

@app.post("/optimize", status_code=202)
def start_optimization(request: OptimizationRequest):
    task = optimize_car_task.delay(request.n_trials)
    return {"task_id": task.id, "status": "Processing started"}

@app.get("/status/{task_id}")
def get_status(task_id: str):
    task_result = AsyncResult(task_id, app=celery_app)
    
    response = {"status": task_result.state}
    
    if task_result.state == 'SUCCESS':
        response["data"] = task_result.result
    elif task_result.state == 'FAILURE':
        response["error"] = str(task_result.result)
        
    return response