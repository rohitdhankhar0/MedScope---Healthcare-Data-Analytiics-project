import sqlite3
import pandas as pd
from sklearn.preprocessing import PolynomialFeatures
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import LinearRegression
import pickle
import os


def train_models():

    conn = sqlite3.connect("healthcare.db")
    cursor = conn.cursor()

    # 🔹 Check total rows
    cursor.execute("SELECT COUNT(*) FROM patient_data")
    print("Total rows in DB:", cursor.fetchone()[0])

    # 🔹 Check distinct diseases
    cursor.execute("SELECT DISTINCT disease FROM patient_data")
    print("Diseases in DB:", cursor.fetchall())

    # 🔹 Get combinations
    cursor.execute("SELECT DISTINCT hospital_id, disease FROM patient_data")
    combos = cursor.fetchall()

    print("\nAll combinations:", combos)
    for hospital_id, disease in combos:

        print(f"\nProcessing: Hospital {hospital_id}, Disease: {disease}")

        # 🔹 Aggregate data by date
        cursor.execute("""
        SELECT date, SUM(active) 
        FROM patient_data 
        WHERE hospital_id=? AND disease=?
        GROUP BY date
        ORDER BY date
        """, (hospital_id, disease))

        rows = cursor.fetchall()

        print("Rows fetched (after GROUP BY):", len(rows))

        if len(rows) > 0:
            print("Sample rows:", rows[:3])

        if not rows:
            print("No data found")
            continue

      
        data = pd.DataFrame(rows, columns=["Date", "Cases"])
        print("DataFrame created. Shape:", data.shape)

      
        data["Date"] = pd.to_datetime(data["Date"], dayfirst=True, errors="coerce")
        print("After date conversion:\n", data["Date"].head())

        data = data.dropna(subset=["Date"])
        print("After dropping invalid dates:", len(data))

        if len(data) < 2:
            print("Skipping due to insufficient data after cleaning")
            continue

        # 🔹 Feature engineering
        data = data.sort_values("Date")
        data["Days"] = (data["Date"] - data["Date"].min()).dt.days

        X = data[["Days"]]
        y = data["Cases"]

        # 🔹 Model
        model = make_pipeline(
            PolynomialFeatures(2),
            LinearRegression()
        )

        model.fit(X, y)

        # 🔹 Save model
        os.makedirs("models", exist_ok=True)

        # Fix filename issue (spaces)
        safe_disease = disease.replace(" ", "_")

        model_path = f"models/model_{hospital_id}_{safe_disease}.pkl"

        pickle.dump(model, open(model_path, "wb"))

        print(f"Model saved: {model_path}")

    conn.close()


if __name__ == "__main__":
    train_models()