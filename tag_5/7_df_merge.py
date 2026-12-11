import pandas as pd

# DataFrame 1: Produkte
df_products = pd.DataFrame(
    {
        "id": [1, 2, 3],
        "name": ["Laptop", "Monitor", "Maus"],
        "price": [1299.99, 249.99, 29.99],
    }
)

# DataFrame 2: Lagerbestand
df_stock = pd.DataFrame(
    {
        "id": [1, 2, 3],
        "stock": [5, 12, 50],
        "warehouse": ["Berlin", "Hamburg", "München"],
    }
)

df_merged = pd.merge(df_products, df_stock, on="id")
print(df_merged)
