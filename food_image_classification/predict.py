
"""Inference using the Weighted Soft Voting ensemble."""

from pathlib import Path
from functools import lru_cache
from io import BytesIO

import joblib
import numpy as np
from PIL import Image
from skimage.feature import hog


@lru_cache(maxsize=1)
def load_artifacts():
    """Load the saved ensemble model only once."""

    models_path = Path(__file__).resolve().parent / "models"

    ensemble_path = models_path / "ensemble_model.joblib"

    if not ensemble_path.exists():
        raise FileNotFoundError(
            f"Ensemble model not found: {ensemble_path}"
        )

    ensemble = joblib.load(ensemble_path)

    return ensemble


def extract_image_features(image_path):
    """Apply the same preprocessing and HOG extraction used during training."""

    with Image.open(image_path) as source:
        img = source.convert("RGB")

    # Resize while preserving aspect ratio
    img.thumbnail((100, 100))

    # Create a white 100x100 background
    canvas = Image.new("RGB", (100, 100), "white")

    # Center the image
    canvas.paste(
        img,
        ((100 - img.width) // 2, (100 - img.height) // 2)
    )

    # Save and reload as JPEG to match the training preprocessing
    buffer = BytesIO()
    canvas.save(buffer, format="JPEG")
    buffer.seek(0)

    with Image.open(buffer) as processed:
        gray_image = np.array(processed.convert("L"))

    # Extract HOG features
    features = hog(
        gray_image,
        orientations=9,
        pixels_per_cell=(8, 8),
        cells_per_block=(2, 2),
        block_norm="L2-Hys"
    )

    return features.reshape(1, -1)


def predict_image(image_path):
    """
    Predict a fruit using Weighted Soft Voting.

    Returns:
        tuple: (predicted fruit name, winning class probability)
    """

    # 1. Extract HOG features
    features = extract_image_features(image_path)

    # 2. Load ensemble components
    ensemble = load_artifacts()

    logistic_model = ensemble["logistic_model"]
    knn_model = ensemble["knn_model"]

    weights = ensemble["weights"]
    classes = ensemble["classes"]
    knn_class_order = ensemble["knn_class_order"]

    # 3. Get probabilities from both models
    lr_probabilities = logistic_model.predict_proba(features)

    knn_probabilities = knn_model.predict_proba(features)

    # 4. Align KNN classes with Logistic Regression classes
    knn_probabilities = knn_probabilities[:, knn_class_order]

    # 5. Apply Weighted Soft Voting
    lr_weight, knn_weight = weights

    final_probabilities = (
        lr_weight * lr_probabilities
        + knn_weight * knn_probabilities
    ) / (lr_weight + knn_weight)

    # 6. Get the predicted class
    predicted_index = np.argmax(final_probabilities, axis=1)[0]

    predicted_name = str(classes[predicted_index])

    # Probability of the predicted class
    score = float(final_probabilities[0, predicted_index])

    return predicted_name, score
