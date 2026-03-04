import os
import pandas as pd
from sqlalchemy import create_engine, text

# -----------------------------------
# DATABASE CONNECTION
# -----------------------------------
# For SQLite (no server required)
#engine = create_engine("sqlite:///retail.db", echo=False)
engine = create_engine("postgresql+psycopg2://postgres:password@localhost:5432/retail_db")


def load_data():

    print("Starting load process...")

    # -----------------------------------
    # READ TRANSFORMED DATA
    # -----------------------------------
    df = pd.read_csv("data/processed/sales_transformed.csv")

    # -----------------------------------
    # LOAD DIM_CUSTOMER
    # -----------------------------------
    dim_customer = df[["customer_id"]].drop_duplicates()

    dim_customer.to_sql(
        "dim_customer",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )

    print("dim_customer loaded.")

    # -----------------------------------
    # LOAD DIM_PRODUCT
    # -----------------------------------
    dim_product = df[["product", "category"]].drop_duplicates()
    dim_product.columns = ["product_name", "category"]

    dim_product.to_sql(
        "dim_product",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )

    print("dim_product loaded.")

    # -----------------------------------
    # LOAD DIM_DATE
    # -----------------------------------
    dim_date = df[["order_date", "year", "month"]].drop_duplicates()

    dim_date.to_sql(
        "dim_date",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )

    print("dim_date loaded.")

    # -----------------------------------
    # LOAD FACT TABLE
    # -----------------------------------
    fact_sales = df[
        ["order_id", "customer_id", "product", "order_date",
         "quantity", "total_amount"]
    ]

    fact_sales.to_sql(
        "fact_sales",
        engine,
        if_exists="replace",
        index=False,
        chunksize=100,
        method="multi"
    )

    print("fact_sales loaded.")

    # -----------------------------------
    # VERIFY ROW COUNT
    # -----------------------------------
    with engine.connect() as conn:
        result = conn.execute(text("SELECT COUNT(*) FROM fact_sales"))
        count = result.scalar()
        print(f"Total rows in fact_sales: {count}")


if __name__ == "__main__":
    load_data()