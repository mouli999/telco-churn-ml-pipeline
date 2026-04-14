
import pandas as pd
import sqlite3

def store_features():
    input_path = "data/gold/gold_telco.csv"
    
    df = pd.read_csv(input_path)

    # Create SQLite DB
    conn = sqlite3.connect("data/gold/telco.db")

    # Store table
    df.to_sql("customer_features", conn, if_exists="replace", index=False)

    print("Feature store (SQLite) created successfully!")

if __name__ == "__main__":
    store_features()