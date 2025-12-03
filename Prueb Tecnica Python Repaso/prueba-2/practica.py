# Importaciones
import pandas as pd
import json

# Lectura de data
with open('../FuentesInformacion/cliente.json', 'r', encoding='utf-8') as file:
    data_cliente = json.load(file)

data_venta = pd.read_json('../FuentesInformacion/venta.json')

df_venta = pd.DataFrame(data_venta)
df_cliente = pd.DataFrame(data_cliente['clientes'])

# Tranformaciones
df_venta['producto'] = df_venta['producto'].str.lower().str.strip()
df_venta.rename(columns={'cliente_id': 'id_cliente'}, inplace=True)
df_cliente_activo = df_cliente.query('estado=="activo"')
print("====================================")
df_ventas_cliente = df_cliente.merge(
    df_venta, left_on='id_cliente', right_on='id_cliente', how='inner')

df_ventas_cliente['total_venta'] = (df_ventas_cliente['cantidad'] *
                                    df_ventas_cliente['precio_unitario']).astype(float)

ventas_altas = df_ventas_cliente[df_ventas_cliente['total_venta'] > 200000]
ventas_altas.drop_duplicates(inplace=True)

total_x_ciudad = ventas_altas.groupby(
    'ciudad')['total_venta'].sum().reset_index()
