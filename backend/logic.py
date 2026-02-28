"""
Athlete Injury Risk Prediction Logic Module (ML-based).

This module loads a pre-trained RandomForestClassifier and makes predictions
on new athlete data. The model is loaded once at module initialization for
efficiency and Flask compatibility.
"""

import os
import pickle
import pandas as pd
import numpy as np
import logging

# -------------------------------------------------------------------
# Logging Setup
# -------------------------------------------------------------------
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# -------------------------------------------------------------------
# Model Paths
# -------------------------------------------------------------------
BASE_DIR = os.path.dirname(__file__)
MODEL_PATH = os.path.join(BASE_DIR, "models", "injury_model.pkl")
FEATURES_PATH = os.path.join(BASE_DIR, "models", "features.pkl")

# Global model objects
_model = None
_features = None
_model_loaded = False


# -------------------------------------------------------------------
# Load Model (Runs Once at Import)
# -------------------------------------------------------------------
def _load_model():
    global _model, _features, _model_loaded

    if _model_loaded:
        return

    try:
        if not os.path.exists(MODEL_PATH):
            raise FileNotFoundError(f"Model file not found: {MODEL_PATH}")

        if not os.path.exists(FEATURES_PATH):
            raise FileNotFoundError(f"Features file not found: {FEATURES_PATH}")

        with open(MODEL_PATH, "rb") as f:
            _model = pickle.load(f)

        with open(FEATURES_PATH, "rb") as f:
            _features = pickle.load(f)

        _model_loaded = True
        logger.info("Model loaded successfully")

    except Exception as e:
        logger.error(f"Failed to load model: {str(e)}")
        raise


# Load model at module import
_load_model()


# -------------------------------------------------------------------
# Prediction Function
# -------------------------------------------------------------------
def predict_injury_risk(input_data: dict) -> dict:
    """
    Predict injury risk using trained RandomForestClassifier.
    """

    try:
        # ---------------- Validation ----------------
        if not input_data or not isinstance(input_data, dict):
            raise ValueError("input_data must be a non-empty dictionary")

        if _model is None or _features is None:
            raise RuntimeError("Model not loaded.")

        # ---------------- DataFrame Creation ----------------
        df = pd.DataFrame([input_data])
        df_encoded = pd.get_dummies(df, drop_first=True)

        # Align features with training
        X = df_encoded.reindex(columns=_features, fill_value=0)

        # ---------------- Prediction ----------------
        prediction = _model.predict(X)[0]

        probabilities = _model.predict_proba(X)[0]
        class_index = np.where(_model.classes_ == prediction)[0][0]
        probability = float(probabilities[class_index])

        return {
            "success": True,
            "risk_level": str(prediction),
            "probability": round(probability, 4)
        }

    except ValueError as ve:
        logger.warning(f"Validation error: {str(ve)}")
        return {
            "success": False,
            "error": f"Invalid input: {str(ve)}",
            "risk_level": None,
            "probability": None
        }

    except RuntimeError as re:
        logger.error(f"Runtime error: {str(re)}")
        return {
            "success": False,
            "error": f"Model error: {str(re)}",
            "risk_level": None,
            "probability": None
        }

    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return {
            "success": False,
            "error": f"Prediction failed: {str(e)}",
            "risk_level": None,
            "probability": None
        }


# Backward compatibility alias
predict_risk = predict_injury_risk


# -------------------------------------------------------------------
# Model Info Function
# -------------------------------------------------------------------
def get_model_info() -> dict:
    if _model is None or _features is None:
        return {"loaded": False, "error": "Model not loaded"}

    return {
        "loaded": True,
        "n_features": len(_features),
        "features": _features,
        "classes": list(_model.classes_),
        "n_classes": len(_model.classes_)
    }