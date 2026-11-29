
from datetime import datetime
from pathlib import Path

import joblib
import pandas as pd


# Locate the CivicTrack project directory
PROJECT_DIR = Path(__file__).resolve().parents[3]

MODEL_PATH = (
    PROJECT_DIR
    / "analytics"
    / "outputs"
    / "ml"
    / "models"
    / "priority_classification_model.joblib"
)


# Load the trained model
if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Priority model not found: {MODEL_PATH}"
    )

priority_model = joblib.load(MODEL_PATH)


def predict_priority(
    title: str,
    description: str,
    category_name: str,
    department_name: str,
    area: str
):
    """
    Predict complaint priority using the trained ML model.
    This prediction is experimental and does not update the database.
    """

    current_time = datetime.now()

    input_data = pd.DataFrame([
        {
            "title": title,
            "description": description,
            "category_name": category_name,
            "department_name": department_name,
            "area": area,
            "submission_day": current_time.weekday(),
            "submission_hour": current_time.hour,
        }
    ])

    predicted_priority = priority_model.predict(
        input_data
    )[0]

    return {
        "predicted_priority": str(predicted_priority),
        "model": "Logistic Regression",
        "experimental": True,
        "warning": (
            "Experimental prediction based on only "
            "35 prepared historical complaints. "
            "Do not use as the sole basis for operational decisions."
        )
    }
