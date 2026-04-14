from src.ingestion import ingest_data
from src.cleaning import clean_data
from src.feature_engineering import feature_engineering
from src.store_features import store_features
from src.model import train_model


def run_pipeline():
    print(" Pipeline started...")

    ingest_data()
    print(" Ingestion done")

    clean_data()
    print(" Cleaning done")

    feature_engineering()
    print(" Feature Engineering done")

    store_features()
    print(" Feature Store done")

    train_model()
    print(" Model Training done")

    print(" Pipeline completed successfully!")


if __name__ == "__main__":
    run_pipeline()