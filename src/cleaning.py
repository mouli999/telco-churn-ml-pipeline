
import pandas as pd

def clean_data():
    input_path = "data/bronze/raw_telco.csv"
    output_path = "data/silver/cleaned_telco.csv"

    df = pd.read_csv(input_path)

    print("Before cleaning:")
    print(df.info())

    # Fix TotalCharges (very important)
    df['TotalCharges'] = pd.to_numeric(df['TotalCharges'], errors='coerce')

    # Fill missing values
    df.fillna(0, inplace=True)

    print("After cleaning:")
    print(df.info())

    df.to_csv(output_path, index=False)

    print("Data cleaned and saved to Silver layer!")

if __name__ == "__main__":
    clean_data()