Telco Customer Churn ML Pipeline

Project Overview

This project builds an end-to-end ML pipeline using the Telco Customer Churn dataset.

Steps Implemented

- Bronze Layer: Data ingestion
- Silver Layer: Data cleaning & validation
- Gold Layer: Feature engineering
- Feature Store: SQLite storage
- ML Model: Logistic Regression
- Orchestration: Python pipeline

How to Run

Install dependencies:
pip install -r requirements.txt

Run pipeline:
python -m pipelines.main_pipeline

Output

- Model Accuracy: ~80%
- Classification report generated

Tools Used

- Python
- Pandas
- Scikit-learn
- SQLite

Author

Mouli K