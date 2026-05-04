import os
import joblib
import pandas as pd

# Go from: inference/ -> invoice_flagging/ (project root)
BASE_DIR = os.path.dirname(os.path.dirname(__file__))

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "predict_freight_model.pkl"
)


def load_model(model_path: str = MODEL_PATH):
    if not os.path.exists(model_path):
        raise FileNotFoundError(
            f"Model file not found at: {model_path}"
        )

    return joblib.load(model_path)


def predict_freight_cost(input_data):
    try:
        model = load_model()

        input_df = pd.DataFrame(input_data)

        predictions = model.predict(input_df)

        input_df["Predicted_Freight"] = predictions.round()

        return input_df

    except Exception as e:
        return {
            "error": str(e),
            "expected_features": (
                list(getattr(model, "feature_names_in_", []))
                if "model" in locals() and model is not None
                else "Model failed to load"
            )
        }