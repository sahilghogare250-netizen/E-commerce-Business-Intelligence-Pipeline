from scripts.extract import load_data
from scripts.clean import clean_data
from scripts.tranform import transform_data
from scripts.analysis import analysis_data
from logger import logger

def main():
    try:
        logger.info("Starting data pipeline...")

        data = load_data()
        cleaned_data = clean_data(data)
        final_df = transform_data(cleaned_data)
        analysis_data(final_df)

        logger.info("Pipeline executed successfully")

    except Exception as e:
        logger.error(f"Pipeline error: {str(e)}")

if __name__ == "__main__":
    main()