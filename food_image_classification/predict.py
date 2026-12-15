
"""Inference using the existing Fruits-360 HOG classifier."""

from pathlib import Path
from functools import lru_cache
from io import BytesIO

import joblib
import numpy as np
from PIL import Image
from skimage.feature import hog


@lru_cache(maxsize=1)
def load_artifacts():
    root = Path(__file__).resolve().parent / "models"

    model = joblib.load(
        root / "logistic_regression_model.joblib"
    )

    return model


def predict_image(path):
    with Image.open(path) as source:
        img = source.convert("RGB")

    img.thumbnail((100, 100))

    canvas = Image.new("RGB", (100, 100), "white")
    canvas.paste(
        img,
        ((100 - img.width) // 2, (100 - img.height) // 2)
    )

    # Match the notebook's intermediate JPEG save and reload.
    buffer = BytesIO()
    canvas.save(buffer, format="JPEG")
    buffer.seek(0)

    with Image.open(buffer) as processed:
        array = np.array(processed.convert("L"))

    features = hog(
        array,
        orientations=9,
        pixels_per_cell=(8, 8),
        cells_per_block=(2, 2),
        block_norm="L2-Hys"
    )

    model = load_artifacts()

    # Pass raw HOG features.
    # The Pipeline applies StandardScaler internally.
    features = features.reshape(1, -1)

    label = str(model.predict(features)[0])

    scores = dict(
        zip(model.classes_, model.predict_proba(features)[0])
    )

    return label, float(scores[label])
