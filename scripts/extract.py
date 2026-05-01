import pandas as pd
from logger import logger
def load_data():
  try:
    logger.info("Loading raw datasets..")  

    data={
      "orders":pd.read_csv("data/raw/orders.csv"),
      "customers": pd.read_csv("data/raw/customers.csv"),
      "items": pd.read_csv("data/raw/items.csv"),
      "products": pd.read_csv("data/raw/products.csv"),
      "payments": pd.read_csv("data/raw/payments.csv"),
      "reviews": pd.read_csv("data/raw/order_reviews.csv")
    }

    logger.info("All datasets loaded successfully")

    return data
  except Exception as e:
    logger.error(f"Error in extract : {str(e)}")
    