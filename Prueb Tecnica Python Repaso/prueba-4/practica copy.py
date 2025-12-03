import requests
import pandas as pd

# Extraccion
urls = {
    "products": "https://dummyjson.com/products",
    "users": "https://dummyjson.com/users",
    "carts": "https://dummyjson.com/carts"
}

data = {name: requests.get(url).json() for name, url in urls.items()}

products = data["products"]
users = data["users"]
carts = data["carts"]

dt_carts = pd.DataFrame(carts['carts'])
dt_products = pd.DataFrame(products['products'])
dt_users = pd.DataFrame(users['users'])


# Transformaciones

# ========================= Users =========================
# Limpieza de columnas no esenciales: password, ssn, etc
# Genera una tabla purchases relacionando userId con cada carrito.
dt_users.drop(columns=['password', 'ssn'], inplace=True)
purchases = dt_carts[['id', 'userId', 'total', 'totalProducts']].copy()
purchases = purchases.rename(columns={
    'id': 'purchase_id',
    'userId': 'user_id',
    'totalProducts': 'total_products'
})


# =========================     Products
# Elimina columnas que no vas a usar (meta, images, thumbnail).
# Convierte price y discountPercentage a float.
# Calcula el precio final con descuento:

dt_products.drop(columns=['meta', 'images', 'thumbnail'], inplace=True)
dt_products[['price', 'discountPercentage']] = dt_products[[
    'price', 'discountPercentage']].astype(float)
dt_products['final_price'] = dt_products['price'] * \
    (1 - dt_products['discountPercentage']/100)
print("columnas; ", dt_products.columns)
#  ======================== Carts / Purchases ========================
# Expande la columna products que es lista de productos por carrito.
# Crea una tabla purchase_products con: purchase_id, product_id, quantity
# Explode la columna 'products': cada producto en una fila
carts_exp = dt_carts.explode('products')
products_exp = pd.json_normalize(carts_exp['products'])
# Agregar columnas importantes del carrito
products_exp['purchase_id'] = carts_exp['id'].values
products_exp['userId'] = carts_exp['userId'].values
products_exp['total'] = carts_exp['total'].values

# Seleccionar las columnas finales necesarias para purchase_products
purchase_products = products_exp[['purchase_id', 'id', 'quantity', 'userId']]
purchase_products = purchase_products.rename(columns={'id': 'product_id'})


# MERGE
# 1) Merge purchase_products con dt_products
pp_products = pd.merge(
    purchase_products,
    dt_products[['id', 'final_price']],
    left_on='product_id',
    right_on='id',
    how='left'
)
print(purchase_products['product_id'].dtype)
print(dt_products['id'].dtype)

pp_products.drop(columns=['id'], inplace=True)
print(pp_products.head())
