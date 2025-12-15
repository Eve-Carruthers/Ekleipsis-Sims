from pydantic import BaseModel, Field
from typing import Optional, Dict, Any

class OptimizationRequest(BaseModel):
    team_name: str
    n_trials: int = Field(default=20, ge=5, le=100, description="Number of design iterations")

class CarResult(BaseModel):
    lap_time: float
    parameters: Dict[str, float]
    stl_filename: str
    download_url: str