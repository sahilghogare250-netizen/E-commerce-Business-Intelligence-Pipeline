import matplotlib.pyplot as plt
import seaborn as sns
from logger import logger
def analysis_data(df):
 try:
    logger.info("Analyzing data..")

    revenue = df.groupby("order_month")["total_price"].sum().sort_index()
    plt.figure(figsize=(10,5))
    sns.lineplot(x=revenue.index.astype(str),y=revenue.values)
    plt.title(" Monthly Revenue trend")
    plt.xlabel("Month")
    plt.ylabel(" Total Revenue")
    plt.xticks(rotation=45)
    
    plt.tight_layout()
    plt.savefig("outputs/charts/Revenue_trend.png")
    plt.close()


    top_product= (
        df.groupby("product_category_name")["total_price"].sum().sort_values(ascending=False).head(10)
        
        )
    
    avg_rating= df.groupby("product_category_name")["review_score"].mean()

    top_categories_rating = avg_rating.loc[top_product.index]


    plt.figure(figsize=(10,5))
    sns.barplot(x=top_product.index,y=top_product.values)

    plt.title("Top 10 Categories by Revenue")
    plt.xlabel("Category")
    plt.ylabel(" Revenue")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig("outputs/charts/top_categories_revenue.png")
    plt.close()


    plt.figure(figsize=(10,5))
    sns.barplot(x=top_categories_rating.index,y=top_categories_rating.values)
    plt.title("Average Rating of Top Revenue Categories")

    plt.xlabel("Category")
    plt.ylabel(" Average Review Score")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig("outputs/charts/top_categories_rating.png")
    plt.close()

    
    customer_loc = df.groupby("customer_city")["customer_id"].nunique().sort_values(ascending=False).head(10)

    plt.figure(figsize=(10,5))
    sns.barplot(x=customer_loc.index,y=customer_loc.values)
    plt.title(" Cities with most Customers")
    plt.xlabel("City")
    plt.ylabel("Customers")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig("outputs/charts/most_customers.png")
    plt.close()

    
    regions_revenue= df.groupby("customer_city")["total_price"].sum().sort_values(ascending=False).head(10)

    plt.figure(figsize=(10,5))
    sns.barplot(x=regions_revenue.index,y=regions_revenue.values)
    plt.title("Top 10 Cities by Revenue")
    plt.xlabel("City")
    plt.ylabel("Revenue")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig("outputs/charts/high_revenue_cities.png")
    plt.close()

    
    df["delay_day"] = (df["order_delivered_customer_date"]- df["order_estimated_delivery_date"]).dt.days

    df["delivery_month"] = df["order_delivered_customer_date"].dt.month

    clean_df = df[df["delay_day"] > 0].copy()

    delay_time = clean_df.groupby("delivery_month")["delay_day"].mean().sort_index()

    delay_rating = clean_df.groupby("review_score")["delay_day"].mean().sort_values()


    plt.figure(figsize=(10,5))
    plt.subplot(1,2,1)
    sns.barplot(x=delay_time.index,y=delay_time.values)
    plt.title("Delivery Delay")
    plt.xlabel("delivery_month")
    plt.ylabel("Delayed days")
    
    plt.subplot(1,2,2)
    sns.barplot(x=delay_rating.index,y=delay_rating.values)
    plt.title("Rating For Delay Delivery")
    plt.xlabel("Rating")
    plt.ylabel("Delay days")
    plt.tight_layout()
    plt.savefig("outputs/charts/delivery_delay_days_with_rating.png")
    plt.close()


    avg_rating_category= df.groupby("product_category_name")["review_score"].mean().sort_values(ascending=True).head(10)

    plt.figure(figsize=(10,5))
    sns.barplot(x=avg_rating_category.index,y=avg_rating_category.values)

    plt.title("Bottom 10 Categories by Average Rating")
    plt.xlabel("Category")
    plt.ylabel("Rating")
    plt.xticks(rotation=45)

    plt.tight_layout()
    plt.savefig("outputs/charts/average_rating_products.png")
    plt.close()

    logger.info("analyzing data completed")

 except Exception as e:
        logger.error(f"Error in analysis_data: {str(e)}")