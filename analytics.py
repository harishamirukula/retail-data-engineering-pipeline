from sqlalchemy import create_engine
import pandas as pd

engine = create_engine("postgresql://postgres:password@localhost:5432/retail_db")

query = """
SELECT category, SUM(total_amount) as revenue
FROM fact_sales f
JOIN dim_product p ON f.product_id = p.product_id
GROUP BY category
ORDER BY revenue DESC;
"""

df = pd.read_sql(query, engine)
print(df)