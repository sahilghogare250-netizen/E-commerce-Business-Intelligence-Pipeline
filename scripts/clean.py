import pandas as pd 
from logger import logger
def clean_data(data):

   try:
    logger.info("starting cleaning process..")
    
    orders = data["orders"]
    items = data["items"]
    products = data["products"]
    customers = data["customers"]
    payments = data["payments"]
    reviews = data["reviews"]

    orders["order_purchase_timestamp"] = pd.to_datetime(orders["order_purchase_timestamp"])
    orders["order_delivered_customer_date"] = pd.to_datetime(orders["order_delivered_customer_date"])
    orders["order_estimated_delivery_date"] = pd.to_datetime(orders["order_estimated_delivery_date"])
    orders.dropna(subset=["order_id", "customer_id"], inplace=True)
    
    items.drop_duplicates(inplace=True)

    products["product_category_name"].fillna("unknown", inplace=True)

    customers["customer_city"] = customers["customer_city"].str.lower()

    payments["payment_value"] = payments["payment_value"].astype(float)

    reviews["review_score"].fillna(0, inplace=True)

    logger.info("Data cleaning completed")

    return {
            "orders": orders,
            "items": items,
            "products": products,
            "customers": customers,
            "payments": payments,
            "reviews": reviews
        }
   
   except Exception as e:
    logger.error(f"Error in clean: {str(e)}")