"""
ml/model_store.py

DataSentinel AI
Model Persistence Layer

Purpose
-------
- Save trained ML models
- Load trained ML models
- Check model availability
- Version model artifacts

Storage
-------
models/
    quality_model.joblib
    quality_model_v2.joblib
"""

from __future__ import annotations

import os
import joblib

from datetime import datetime
from typing import Any


MODEL_DIRECTORY = "models"


def ensure_model_directory() -> None:
    """
    Create model storage directory.
    """

    os.makedirs(
        MODEL_DIRECTORY,
        exist_ok=True
    )


def save_model(
    model: Any,
    model_name: str = "quality_model"
) -> str:
    """
    Save model to disk.

    Returns
    -------
    Saved file path
    """

    ensure_model_directory()

    path = os.path.join(
        MODEL_DIRECTORY,
        f"{model_name}.joblib"
    )

    joblib.dump(
        model,
        path
    )

    return path


def load_model(
    model_name: str = "quality_model"
):
    """
    Load model from disk.
    """

    path = os.path.join(
        MODEL_DIRECTORY,
        f"{model_name}.joblib"
    )

    if not os.path.exists(path):
        return None

    return joblib.load(path)


def model_exists(
    model_name: str = "quality_model"
) -> bool:
    """
    Check if model exists.
    """

    path = os.path.join(
        MODEL_DIRECTORY,
        f"{model_name}.joblib"
    )

    return os.path.exists(path)


def save_versioned_model(
    model: Any,
    prefix: str = "quality_model"
) -> str:
    """
    Save model with timestamp.
    """

    ensure_model_directory()

    timestamp = datetime.now().strftime(
        "%Y%m%d_%H%M%S"
    )

    filename = (
        f"{prefix}_{timestamp}.joblib"
    )

    path = os.path.join(
        MODEL_DIRECTORY,
        filename
    )

    joblib.dump(
        model,
        path
    )

    return path


def list_models() -> list[str]:
    """
    List all saved models.
    """

    ensure_model_directory()

    files = []

    for file in os.listdir(
        MODEL_DIRECTORY
    ):

        if file.endswith(".joblib"):
            files.append(file)

    return sorted(files)


# ------------------------------------------
# TEST
# ------------------------------------------

if __name__ == "__main__":

    print(
        "Available Models:"
    )

    print(
        list_models()
    )