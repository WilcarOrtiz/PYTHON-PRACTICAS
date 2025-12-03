import pandas as pd
import json

# Extraccion
data_venta = pd.read_json('../FuentesInformacion/venta.json')
with open('../FuentesInformacion/cliente.json', 'r', encoding='utf-8') as f:
    data = json.load(f)

data_cliente = pd.DataFrame(data['clientes'])

# Transformacion
data_venta['producto'] = data_venta['producto'].str.lower().str.strip()
data_venta.rename(columns={'cliente_id': 'id_cliente'}, inplace=True)

clientes_activos = data_cliente.query('estado == "activo"')
df_unido = data_venta.merge(clientes_activos, on='id_cliente', how='inner')
df_unido['total_venta'] = df_unido['cantidad']*df_unido['precio_unitario']
print(df_unido)
# df_unido = data_venta.merge(data_cliente, left_on='id_cliente', right_on='cliente_id', how='inner')


resumen_ciudad = df_unido.groupby('ciudad')['total_venta'].sum().reset_index()
print(resumen_ciudad)

resumen_ciudad.to_csv('resumen.csv', index=False)
