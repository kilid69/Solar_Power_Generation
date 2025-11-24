from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from app.schemas import PowerPredictionInput, PowerPredictionOutput, ModelInfo, HealthCheck
from app.ml.predictor import ModelPowerPredictor
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI
app = FastAPI(
    title="SOLAR POWER GENERATION API",
    description="Real-time power generation prediction for solar power plant",
    version="1.0.0"
)

# Load model on startup
predictor = ModelPowerPredictor(f"{Path(__file__).parent.resolve()}/model_artifacts")

@app.get("/", response_model=HealthCheck)
async def root():
    """Health check endpoint"""
    return HealthCheck(status="healthy", model_loaded=predictor.is_model_loaded())

@app.get("/health", response_model=HealthCheck)
async def health_check():
    """Detailed health check"""
    return HealthCheck(
        status="healthy" if predictor.is_model_loaded() else "degraded",
        model_loaded=predictor.is_model_loaded(),
        model_name=predictor.get_model_info().get("model_name")
    )

@app.post("/predict_power_generation", response_model=PowerPredictionOutput)
async def predict_power_generation(input_data: PowerPredictionInput):
    """
    Predict power generation in the next days
    """
    try:
        # Convert Pydantic model to dict
        features = input_data.model_dump()
        
        # Make prediction
        prediction_result = predictor.predict(features)
        
        return PowerPredictionOutput(**prediction_result)
        
    except Exception as e:
        logger.error(f"Prediction failed: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Prediction error: {str(e)}")

@app.get("/model_info", response_model=ModelInfo)
async def model_info():
    """Get model metadata and feature information"""
    return predictor.get_model_info()

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    logger.error(f"Global error: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )
