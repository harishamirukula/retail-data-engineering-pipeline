import os
import pandas as pd
import random
from faker import Faker

'''fake = Faker()

def generate_sales_data(n=5000):

    # ✅ Create directory if it doesn't exist
    os.makedirs("data/raw", exist_ok=True)

    data = []

    for _ in range(n):
        data.append({
            "order_id": fake.uuid4(),
            "customer_id": random.randint(1000, 2000),
            "product": random.choice(["Laptop", "Phone", "Tablet", "Headphones"]),
            "category": random.choice(["Electronics", "Accessories"]),
            "price": round(random.uniform(50, 2000), 2),
            "quantity": random.randint(1, 5),
            "order_date": fake.date_between(start_date='-2y', end_date='today')
        })

    df = pd.DataFrame(data)
    df.to_csv("data/raw/sales.csv", index=False)
    print("Raw sales data generated!")

if __name__ == "__main__":
    generate_sales_data()'''

os.makedirs("sql")





