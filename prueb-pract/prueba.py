import pandas as pd

# Simular el JSON
data = [
    {
        "customer_id": 1,
        "name": "Ana",
        "orders": [
            {
                "order_id": 101,
                "date": "2023-01-10",
                "items": [
                    {"product_id": "P01", "name": "Laptop", "price": 1200},
                    {"product_id": "P02", "name": "Mouse", "price": 25}
                ]
            }
        ]
    }
]

# 1. DataFrame de clientes
df_customers = pd.json_normalize(data)[['customer_id', 'name']]

# 2. Explode órdenes
df_orders_raw = pd.json_normalize(data)[['customer_id', 'orders']]
df_orders_exploded = df_orders_raw.explode('orders').reset_index(drop=True)

# 3. Normalizar órdenes
df_orders = pd.concat([
    df_orders_exploded[['customer_id']],
    pd.json_normalize(df_orders_exploded['orders'])
], axis=1)

# 4. Explode items
df_items_exploded = df_orders.explode('items').reset_index(drop=True)

# 5. Normalizar items
df_order_items = pd.concat([
    df_items_exploded[['order_id']],
    pd.json_normalize(df_items_exploded['items'])
], axis=1)

# 6. Productos únicos
df_products = df_order_items[['product_id', 'name', 'price']].drop_duplicates('product_id')
