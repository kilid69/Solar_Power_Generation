from pydantic import BaseModel, Field, field_validator
from typing import List, Optional

# Input schema for power prediction
class PowerPredictionInput(BaseModel):
    TIME_DIFF: int = Field(..., ge=0, le=96, description="Time difference as index from the 00:00 each day")
    AMBIENT_TEMPERATURE: float = Field(..., description="Ambient Temperature in degree celsius")
    MODULE_TEMPERATURE: float = Field(..., description="Module Temperature in degree celsius")
    IRRADIATION: float = Field(..., ge=0, description="Irradiation level")

# Output schema for power prediction
class PowerPredictionOutput(BaseModel):
    DC_POWER: float = Field(..., description="DC Power generation prediction")
    Timestamp: str

# Model information schema
class ModelInfo(BaseModel):
    model_name: str
    model_version: str
    feature_columns: List[str]
    training_date: Optional[str]
    # metrics: Dict[str, Any]

# Health check schema
class HealthCheck(BaseModel):
    status: str
    model_loaded: bool
    model_name: Optional[str] = None
