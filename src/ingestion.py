
import pandas as pd
import os

def ingest_data():
    input_path="data/bronze/Telco-Customer-Churn.csv"
    output_path="data/bronze/raw_telco.csv"

    df=pd.read_csv(input_path)

    df.to_csv(output_path,index=False)

    print("Data ingested to Bronze layer")


if __name__=="__main__":
    ingest_data()