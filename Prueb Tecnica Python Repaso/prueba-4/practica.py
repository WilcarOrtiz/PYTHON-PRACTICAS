import requests
import pandas as pd
import json
from tabulate import tabulate


def extraccion():
    """
    Extraccion
    """
    urls = {
        "products": "https://dummyjson.com/products",
        "users": "https://dummyjson.com/users",
        "carts": "https://dummyjson.com/carts"}

    data = {name: requests.get(url).json() for name, url in urls.items()}
    products = data["products"]
    users = data["users"]
    carts = data["carts"]

    dt_carts = pd.DataFrame(carts['carts'])
    dt_products = pd.DataFrame(products['products'])
    dt_users = pd.DataFrame(users['users'])
    return [dt_carts, dt_products, dt_users]


def transformaciones_Comunes(data: pd.DataFrame):
    """
    Limpieza comun
    """
    data.dropna()
    data.dropna(how='all')
    return data


def limpieza_user(data: pd.DataFrame):
    """
    Transformación de datos de usuarios:
    """
    columnas = ['id', 'firstName', 'lastName', 'age', 'gender', 'email']
    df_limpio = data[columnas].copy()
    df_limpio['nombre_completo'] = df_limpio['firstName'] + \
        ' ' + df_limpio['lastName']
    # Eliminar columnas ya combinadas
    df_limpio.drop(['firstName', 'lastName'], axis=1, inplace=True)
    df_limpio['nombre_completo'] = df_limpio['nombre_completo'].str.lower().str.strip()
    return df_limpio


def limpieza_productos(data: pd.DataFrame):
    """
    Limpieza Productos
    """
    data.drop(columns=['sku', 'dimensions', 'warrantyInformation',
                       'shippingInformation', 'availabilityStatus',
                       'reviews', 'returnPolicy', 'meta', 'images',
                       'thumbnail'], inplace=True)

    data['price'] = data['price'].astype(float)
    data['discountPercentage'] = data['discountPercentage'].astype(float)
    data['precio_final'] = data['price'] - \
        (data['price'] * (data['discountPercentage']/100)).round(2)
    return data


def obtener_productos_compra(data: pd.DataFrame):
    """
    Limpieza compra
    """
    data_exp = data.explode('products')
    product_x_compra = pd.json_normalize(data_exp['products'])
    product_x_compra.drop(columns=['thumbnail'], inplace=True)
    product_x_compra['compra_id'] = data_exp['id'].values
    compra = data.drop(columns=['products'])

    return [compra, product_x_compra]


def funciones_nivel_1(productos: pd.DataFrame, user: pd.DataFrame, product_x_compra: pd.DataFrame):
    # Muestra los 10 productos más caros (productos) con sus title y precio_final
    producto_caros = productos.sort_values(
        'precio_final', ascending=False).head(10)
    producto_caros = producto_caros[['title', 'precio_final']].copy()

    # Filtra los usuarios mayores de 30 años y muéstralos por nombre_completo y email.
    user_mayores = user.query('age > 30').sort_values('age', ascending=False)[
        ['nombre_completo', 'email', 'age']].copy()

    # Calcula el precio promedio con descuento (precio_final) de todos los productos.
    productos['precio_final'] = productos['price'] * \
        (1 - productos['discountPercentage'] / 100)
    promedio = productos['precio_final'].mean()

    # En producto_x_compra, calcula el promedio de quantity (cantidad comprada)
    promedio_producto_compra = product_x_compra['quantity'].mean()


def funciones_nivel_2(product_x_compra: pd.DataFrame, productos: pd.DataFrame, user: pd.DataFrame):
    """
    Ejercicios de agrupacion
    """
    # grupa producto_x_compra por compra_id y calcula el total de productos
    product_x_compra_agrupado = product_x_compra.groupby(
        'compra_id')['quantity'].sum().reset_index()
    # En productos, muestra el precio promedio por categoría.
    precio_x_categoria = productos.groupby(
        'category')['price'].mean().reset_index()
    # Agrupa user por gender y calcula la edad promedio.
    edad_pro_gender = user.groupby('gender')['age'].mean().round(
        0).astype(int).reset_index()
    # Agrupa producto_x_compra por id (producto) y calcula cuántas veces ha sido comprado (quantity.sum())
    prod_comp_id = product_x_compra.groupby('id')['quantity'].sum(
    ).sort_values(ascending=False).head(10).reset_index()


def funcion_nivel_3(user: pd.DataFrame, compra: pd.DataFrame, productos: pd.DataFrame, product_x_compra: pd.DataFrame):
    # Une (merge) compra con user usando userId = id, para ver quién hizo cada compra
    compr_user = compra.merge(
        user,
        left_on='userId',
        right_on='id')

    compr_user = compr_user[['id_x', 'discountedTotal', 'nombre_completo']]
    compr_user.rename(columns={'id_x': 'compra_id'}, inplace=True)
    compr_user = compr_user.dropna(thresh=3).sort_values(
        'discountedTotal', ascending=False)

    # Une producto_x_compra con productos usando id (producto) para obtener el nombre y categoría del producto comprado.
    prod_categoria = product_x_compra.merge(productos, on='id')[
        ['id', 'title_y', 'category']]
    # Crea una tabla combinada con la información de: nombre del usuario, producto comprado, cantidad, total de la compra.
    table = compra.merge(product_x_compra, left_on='id', right_on='compra_id')[
        ['total_x', 'userId', 'id_y']].merge(user, left_on='userId', right_on='id').reset_index()
    table = table.rename(columns={
        'total_x': 'total_gastado',
        'userId': 'usuario_id'
    }).drop(columns=['index', 'email', 'id_y', 'id']).sort_values('age', ascending=False)

    # Calcula el total gastado por categoría de producto

def funciones_nivel_4(user: pd.DataFrame, compra: pd.DataFrame, productos: pd.DataFrame, product_x_compra: pd.DataFrame):
    data_pro_comp = product_x_compra.merge(productos, on='id')[['id', 'title_x', 'category', 'total']].groupby(
        'category')['total'].sum().sort_values(ascending=True).reset_index()
    # Muestra los productos más comprados por hombres vs mujeres.
    user.rename(columns={'id': 'user_id'}, inplace=True)
    compra.rename(columns={'id': 'compra_id'}, inplace=True)
    product_x_compra.rename(
        columns={'id': 'product_x_compra_id'}, inplace=True)
    productos.rename(columns={'id': 'producto_id'}, inplace=True)

    print("user: ", user.columns)
    print("compra: ", compra.columns)
    print("product_x_compra: ", product_x_compra.columns)
    print("productos: ", productos.columns)

    compra_usuario = compra.merge(
        user, left_on='userId', right_on='user_id')  # Unir compra y su usuario
    # Unir compra_usuario con producos por compra
    comp_usua_prod_x_compra = compra_usuario.merge(
        product_x_compra, on='compra_id')
    comp_usua_prod_x_compra.drop(columns=['total_x', 'discountedTotal_x', 'userId', 'totalProducts',
                                          'totalQuantity', 'user_id', 'age',  'email', 'nombre_completo', 'title', 'price',  'total_y',
                                          'discountPercentage', 'discountedTotal_y'], inplace=True)

    new_tabla = comp_usua_prod_x_compra.merge(
        productos, left_on='product_x_compra_id', right_on='producto_id')
    productos_genero = (
        new_tabla
        .groupby(['gender', 'title'])['quantity']
        .sum()
        .reset_index()
        .sort_values(['gender', 'quantity'], ascending=[True, False])
    )

    print(productos_genero)

def ejercicio_1(user: pd.DataFrame, compra: pd.DataFrame, productos: pd.DataFrame, product_x_compra: pd.DataFrame):
    # 🧩 1️⃣ Enlazar datos correctamente (Merge básico)
    # 👉 Objetivo: Unir toda la información en una sola tabla completa.
    # Tarea:
    # Une los DataFrames para obtener una tabla final ventas_completas con columnas:
    # nombre_completo | gender | title | category | price | quantity | total | precio_final
    # Verifica que el número de filas coincida con el total de productos vendidos (sum(totalProducts))

    venta_completa = compra.merge(user, left_on='userId', right_on='user_id', )
    venta_completa = venta_completa.merge(product_x_compra, on='compra_id', )
    venta_completa = venta_completa.merge(productos, left_on='title', right_on='title', )
    venta_completa = venta_completa[['nombre_completo', 'gender', 'title', 'category', 'price_y', 'quantity', 'total_y', 'precio_final']].copy()
    
    print(" ")
    print(" ")
    print(" ")
    # Calcula el total gastado por cada usuario (sum(total)).
    total_x_usuario = venta_completa.groupby('nombre_completo')['total_y'].sum().reset_index()
    print("total gastado por cada usuario: ")
    print(total_x_usuario)
    print(" ")
    print(" ")
    print(" ")
    
    # Calcula la cantidad promedio de productos por compra (mean(totalProducts)).
    
    # Muestra el top 3 de productos más vendidos por cantidad (quantity).
    top_3= venta_completa.groupby('title')['quantity'].sum().reset_index().sort_values('quantity', ascending=False)
    print('top 3 de productos más vendidos')
    print(top_3)
    
    # Calcula el promedio del “precio_final” de los productos comprados por hombres vs mujeres.
    print(" ")
    print(" ")
    print(" ")
    #nombre_completo  gender                 title    category  price_y  quantity  total_y  precio_final
    promedio = venta_completa.groupby('gender')['precio_final'].mean().reset_index()    
    print("promedio del “precio_final” de los productos comprados por hombres vs mujeres")
    print(promedio)
    print(" ")
    print(" ")
    print(" ")
    print("Muestra solo los usuarios que compraron más de 3 productos en total.")
    usuarios = venta_completa.query('quantity > 3') 
    print(usuarios)
    print(" ")
    print(" ")
    print(" ")
    print("Muestra las categorías con ventas totales mayores a $2000. ")
    categoria = venta_completa.query('total_y > 2000')[['category']].reset_index(drop=True)
    print(categoria)    
    print(" ")
    print(" ")
    print(" ")
    print("Encuentra el producto más caro vendido por cada género ")
    print(venta_completa)
    print("============")
    idx_maximos = venta_completa.groupby('gender')['price_y'].idxmax()
    caro_x_genero = venta_completa.loc[idx_maximos, ['gender', 'title', 'price_y']]
    print(caro_x_genero)
    
def ejercicio_2(user: pd.DataFrame, compra: pd.DataFrame, productos: pd.DataFrame, product_x_compra: pd.DataFrame):
    """
    """
    #Crea una columna total_calculado = price * quantity y verifica si coincide con total.
    product_x_compra['total_calculado'] = product_x_compra['price'] * product_x_compra['quantity']
    product_x_compra["Iguales"] = product_x_compra['total_calculado'] == product_x_compra['total']
    
    user['rango_edad'] = 'N/A'
    user.loc[user['age']<25, 'rango_edad'] = 'joven'
    user.loc[user['age']>40, 'rango_edad'] = 'Mayor'
    user.loc[(user['age'] >= 25) & (user['age'] <= 40), 'rango_edad'] = 'Adulto'
    
        
    resumen = pd.pivot_table(
    user,
    index='rango_edad',
    columns='gender',
    values='age',
    aggfunc='mean')
    resumen = resumen.fillna(0)
    print("=================")
    print(resumen)
    print("=================")

    promedio_gasto_rango_edad = user.groupby('rango_edad')['age'].mean().round(0).astype(int).reset_index().sort_values('age')
    
    print(promedio_gasto_rango_edad)
    
    
def funciones_nivel_5(user: pd.DataFrame, compra: pd.DataFrame, productos: pd.DataFrame, product_x_compra: pd.DataFrame):
    """
    Funciones avanzadas
    """
    user.rename(columns={'id': 'user_id'}, inplace=True)
    compra.rename(columns={'id': 'compra_id'}, inplace=True)
    product_x_compra.rename(columns={'id': 'product_x_compra_id'}, inplace=True)
    productos.rename(columns={'id': 'producto_id'}, inplace=True)

    # Ejercicio 1
    ejercicio_1(user, compra, productos, product_x_compra)
    ejercicio_2(user, compra, productos, product_x_compra)

def valicacion_consistencia(user: pd.DataFrame, compra: pd.DataFrame, productos: pd.DataFrame, product_x_compra: pd.DataFrame):
    user.rename(columns={'id': 'user_id'}, inplace=True)
    compra.rename(columns={'id': 'compra_id'}, inplace=True)
    product_x_compra.rename(columns={'id': 'product_x_compra_id'}, inplace=True)
    productos.rename(columns={'id': 'producto_id'}, inplace=True)
    
    #USUARIOS SIN COMPRAS   
    usuarios_sin_compra = user[~user['user_id'].isin(compra['userId']) ]
    print("======usuarios_sin_compra=========")
    print(usuarios_sin_compra)




def Pipeline():
    """
    PIPELINE
    """
    [dt_carts, dt_products, dt_users] = extraccion()
    user = limpieza_user(dt_users)
    productos = limpieza_productos(dt_products)
    [compra, product_x_compra] = obtener_productos_compra(dt_carts)

    # funciones_nivel_1(productos, user, product_x_compra)
    # funciones_nivel_2(product_x_compra, productos,user)
    # funcion_nivel_3(user, compra, productos, product_x_compra)
    # funciones_nivel_4(user, compra, productos, product_x_compra)
    # funciones_nivel_5(user, compra, productos, product_x_compra)
    print("======user.columns=========")
    print(user.columns)
    print("=========productos.columns==========")
    print(productos.columns)
    print("========compra.columns==========")
    print(compra.columns)
    print("========product_x_compra.columns==========")
    print(product_x_compra.columns)
    valicacion_consistencia(user, compra, productos, product_x_compra)
    


Pipeline()
