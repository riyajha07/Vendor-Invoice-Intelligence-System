import os
import sqlite3
import pandas as pd
import joblib
from sklearn.linear_model import LinearRegression

BASE_DIR = os.path.dirname(__file__)

MODEL_PATH = os.path.join(
    BASE_DIR,
    "models",
    "predict_freight_model.pkl"
)


def load_freight_data():
    conn = sqlite3.connect(
        r"C:\Users\Riya Jha\Machine Learning Project\data\inventory.db"
    )

    query = """
    SELECT Quantity, Dollars, Freight
    FROM vendor_invoice
    """

    df = pd.read_sql_query(query, conn)
    conn.close()

    return df.fillna(0)


def main():
    df = load_freight_data()

    X = df[["Quantity", "Dollars"]]
    y = df["Freight"]

    model = LinearRegression()
    model.fit(X, y)

    os.makedirs(os.path.dirname(MODEL_PATH), exist_ok=True)

    joblib.dump(model, MODEL_PATH)

    print("Saved To:", MODEL_PATH)
    print("Expected Features:", model.feature_names_in_)


if __name__ == "__main__":
    main()