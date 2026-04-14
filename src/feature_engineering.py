
import pandas as pd

def feature_engineering():
    input_path = "data/silver/cleaned_telco.csv"
    output_path = "data/gold/gold_telco.csv"

    df = pd.read_csv(input_path)

    #  1. Tenure Group
    def tenure_group(x):
        if x <= 12:
            return "0-12"
        elif x <= 24:
            return "12-24"
        elif x <= 48:
            return "24-48"
        else:
            return "48+"

    df['TenureGroup'] = df['tenure'].apply(tenure_group)

    #  2. Charges Ratio
    df['ChargeRatio'] = df['MonthlyCharges'] / (df['tenure'] + 1)

    #  3. Convert target to numeric
    df['Churn'] = df['Churn'].map({'Yes': 1, 'No': 0})

    df.to_csv(output_path, index=False)

    print("Gold layer created successfully!")

if __name__ == "__main__":
    feature_engineering()