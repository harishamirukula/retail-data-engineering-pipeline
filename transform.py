import pandas as pd

def transform_sales():
    df = pd.read_csv("data/raw/sales.csv")

    df["total_amount"] = df["price"] * df["quantity"]
    df["order_date"] = pd.to_datetime(df["order_date"])
    df["year"] = df["order_date"].dt.year
    df["month"] = df["order_date"].dt.month

    df.to_csv("data/processed/sales_transformed.csv", index=False)
    print("Data transformed successfully!")

if __name__ == "__main__":
    transform_sales()