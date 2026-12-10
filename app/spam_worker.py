"""Run the unchanged spam prediction pipeline in its own environment."""
import contextlib
import json
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root / "SpamDetector"))

def main():
    message = json.load(sys.stdin)
    with contextlib.redirect_stdout(sys.stderr):
        from predict import predict_spam
        prediction = predict_spam(message)
    if prediction not in ("Spam", "Ham"):
        raise ValueError(f"Unexpected prediction: {prediction!r}")
    print(json.dumps(prediction))

if __name__ == "__main__":
    main()
