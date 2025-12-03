import pandas as pd
from sqlalchemy import create_engine

"""
Prueba Python
1.age_group
Crea una columna que agrupe a los clientes por rango de edad:

18–30 → "Young"
31–50 → "Adult"
51–70 → "Senior"

2.Simula un descuento del 10% sobre el monto original (purchase_amount_usd):
purchase_discounted=purchase_amount_usd×0.9
"""

data_inicial = pd.read_csv('shopping_behavior_updated.csv')

data_inicial.rename(columns={'Purchase Amount (USD)':'purchase_amount_usd'}, inplace=True)

data_inicial['rango_edad'] = 'N/A'
data_inicial.loc[(data_inicial['Age'] >= 18 )  & (data_inicial['Age'] <= 30), 'rango_edad'] = 'Young'
data_inicial.loc[(data_inicial['Age'] > 30 )  & (data_inicial['Age'] <= 50), 'rango_edad'] = 'Adult'
data_inicial.loc[(data_inicial['Age'] > 50 )  & (data_inicial['Age'] <= 70), 'rango_edad'] = 'Senior'


data_inicial['purchase_discounted']= data_inicial['purchase_amount_usd'] * 0.9


# cadena de conexion 



data_inicial.to_csv('prueba.csv', index=False)