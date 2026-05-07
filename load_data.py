import pandas as pd
import sqlite3

def load_data():

    conn = sqlite3.connect("healthcare.db")
    cursor = conn.cursor()

    df = pd.read_csv("dataset/disease_data.csv")

    df["disease"] = df["disease"].astype(str).str.strip().str.title()
    df["city"] = df["city"].astype(str).str.strip().str.title()

    df["date"] = pd.to_datetime(df["date"], dayfirst=True).dt.strftime("%Y-%m-%d")
    df = df.fillna(0)

    for _, row in df.iterrows():

        cursor.execute(
            "SELECT id FROM hospitals WHERE hospital_code=?",
            (row["hospital_code"],)
        )
        hospital = cursor.fetchone()

        if not hospital:
            cursor.execute(
                "INSERT INTO hospitals (name, hospital_code) VALUES (?,?)",
                (row["hospital_code"], row["hospital_code"])
            )
            conn.commit()

            cursor.execute(
                "SELECT id FROM hospitals WHERE hospital_code=?",
                (row["hospital_code"],)
            )
            hospital = cursor.fetchone()

        hospital_id = hospital[0]
        

        cursor.execute("""
        INSERT INTO patient_data 
        (hospital_id, date, disease, city, cases, death, recovered, active)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            hospital_id,
            row["date"],
            row["disease"],
            row["city"],
            int(row["cases"]),
            int(row["death"]),
            int(row["recovered"]),
            int(row["active"])
        ))

    conn.commit()
    conn.close()

if __name__ == "__main__":
    load_data()