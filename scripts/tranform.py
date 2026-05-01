from logger import logger

def transform_data(data):
    try:
        logger.info("Starting transformation...")

        orders = data["orders"]
        items = data["items"]
        products = data["products"]
        customers = data["customers"]
        payments = data["payments"]
        reviews = data["reviews"]

        df = orders.merge(items, on="order_id", how="inner")
        df = df.merge(products, on="product_id", how="left")
        df = df.merge(customers, on="customer_id", how="left")
        df = df.merge(payments, on="order_id", how="left")
        df = df.merge(reviews, on="order_id", how="left")

        df["order_month"] = df["order_purchase_timestamp"].dt.to_period("M")
        df["total_price"] = df["price"] + df["freight_value"]

        df = df[[
            "order_id",
            "customer_id",
            "product_id",
            "price",
            "payment_value",
            "review_score",
            "customer_city",
            "product_category_name",
            "order_purchase_timestamp",
            "order_delivered_customer_date",
            "order_estimated_delivery_date",
            "order_month",
            "total_price"
        ]]

        df.to_csv("data/processed/final_dataset.csv", index=False)

        logger.info("Transformation completed and dataset saved")

        return df

    except Exception as e:
        logger.error(f"Error in transform: {str(e)}")