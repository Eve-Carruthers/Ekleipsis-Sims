from celery import Celery
import os
from app.core.optimizer import run_optimization_logic

celery_app = Celery(
    "stem_tasks",
    broker=os.getenv("CELERY_BROKER_URL", "redis://redis:6379/0"),
    backend=os.getenv("CELERY_RESULT_BACKEND", "redis://redis:6379/0")
)

@celery_app.task(bind=True)
def optimize_car_task(self, n_trials: int):
    """
    Executes the optimization loop in the background.
    """
    self.update_state(state='PROGRESS', meta={'progress': 0})
    job_id = self.request.id
    
    # Run the heavy lifting
    result = run_optimization_logic(n_trials, job_id)
    
    return result