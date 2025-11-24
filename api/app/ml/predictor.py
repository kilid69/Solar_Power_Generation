import mlflow
import pandas as pd
from datetime import datetime
import logging
import os

# Configure logger
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class ModelPowerPredictor:
    def __init__(self, model_dir: str = "/app/model_artifacts"):
        """
        Initialize predictor with local MLflow model artifacts.
        
        Args:
            model_dir (str): Local path to the folder containing the MLmodel file.
        """
        self.model = None
        self.model_metadata = {}
        self.model_uri = model_dir
        
        self.load_model()
    
    def load_model(self):
        """Load model from local directory"""
        try:
            logger.info(f"Loading model from local path: {self.model_uri}")
            
            # Load the model directly from the folder
            self.model = mlflow.sklearn.load_model(self.model_uri)

            # Extract metadata without needing the MLflow Server
            self.model_metadata = {
                "feature_columns": self._get_feature_columns(),
                "training_date": self._get_creation_time(),
                "model_source": "Local Artifact"
            }
            logger.info("Model loaded successfully")
            
        except Exception as e:
            logger.error(f"Failed to load model: {e}")
            raise RuntimeError(f"Model loading failed: {e}")
    
    def _get_feature_columns(self) -> list:
        """
        Extract feature columns directly from the Scikit-Learn model object
        or fallback to defaults.
        """
        # 1. Try to get features directly from the trained sklearn model
        if hasattr(self.model, "feature_names_in_"):
            return list(self.model.feature_names_in_)
        
        # 2. Fallback Default
        logger.warning("Could not detect features from model, using defaults.")
        return ['TIME_DIFF', 'AMBIENT_TEMPERATURE', 'MODULE_TEMPERATURE', 'IRRADIATION']
    
    def _get_creation_time(self) -> str:
        """Get the directory modification time as an approximation of training time"""
        try:
            # specific file inside the artifact folder
            timestamp = os.path.getmtime(self.model_uri)
            return datetime.fromtimestamp(timestamp).isoformat()
        except:
            return datetime.now().isoformat()

    def predict(self, features: dict) -> dict:
        """
        Make prediction from feature dictionary
        """
        if not self.model:
            raise RuntimeError("Model not loaded")
        
        # Convert input dict to DataFrame
        df = pd.DataFrame([features])
        
        # Check and reorder columns
        required_features = self.model_metadata["feature_columns"]
        
        # Validation: Check if columns are missing
        missing_cols = [col for col in required_features if col not in df.columns]
        if missing_cols:
            raise ValueError(f"Missing features: {missing_cols}")
        
        # Select only required columns in the correct order
        df = df[required_features]
        
        # Make prediction
        prediction = self.model.predict(df)[0]
        
        return {
            "DC_POWER": round(prediction, 2),
            "Timestamp": datetime.now().isoformat(),
        }
    
    def is_model_loaded(self) -> bool:
        return self.model is not None

    def get_model_info(self) -> dict:
        return self.model_metadata