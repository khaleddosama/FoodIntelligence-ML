"""Read-only prediction using the saved numeric pipeline."""
import json
import sys
from pathlib import Path
import joblib
import pandas as pd
import math

root = Path(__file__).resolve().parents[1] / "food_price_prediction"
cols = ["adm1_name", "mkt_name", "cm_name", "um_name"]
def main():
    req = json.load(sys.stdin)
    encoder = joblib.load(root / "models/encoder.pkl")
    enc_cols = list(encoder.feature_names_in_)
    categories = dict(zip(enc_cols, encoder.categories_))
    if req["action"] == "options":
        df = pd.read_csv(root / "data/wfp_market_food_prices.csv", encoding="latin1", usecols=enc_cols + ["mp_year"])
        df = df[df.adm0_name == "India"].copy()
        df["adm1_name"] = df["adm1_name"].fillna("Unknown")
        for col in enc_cols:
            df = df[df[col].isin(categories[col])]
        for col in set(enc_cols) - set(cols):
            if len(categories[col]) != 1:
                raise ValueError("Expected a fixed category for " + col)
        rows = df[cols].drop_duplicates().sort_values(cols).values.tolist()
        print(json.dumps({"rows": rows, "min_year": int(df.mp_year.min()), "max_year": int(df.mp_year.max())}))
        return
    data = req["data"]
    for col in enc_cols:
        if col not in cols:
            if len(categories[col]) != 1:
                raise ValueError("Expected fixed category for " + col)
            data[col] = categories[col][0]
        if data[col] not in categories[col]:
            raise ValueError("Unknown category: " + col)
    model = joblib.load(root / "models/best_model.pkl")
    scaler = joblib.load(root / "models/scaler.pkl")
    num_cols = list(scaler.feature_names_in_)
    frame = pd.DataFrame([data])
    encoded = pd.DataFrame(encoder.transform(frame[enc_cols]), columns=encoder.get_feature_names_out(enc_cols))
    features = pd.concat([frame[num_cols].copy(), encoded], axis=1)
    features[num_cols] = scaler.transform(features[num_cols])
    features = features.reindex(columns=model.feature_names_in_, fill_value=0)
    value = float(model.predict(features)[0])
    if not math.isfinite(value):
        raise ValueError("Invalid prediction")
    print(json.dumps(value))

if __name__ == "__main__":
    main()
