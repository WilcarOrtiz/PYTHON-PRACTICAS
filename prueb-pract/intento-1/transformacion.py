import pandas as pd
from sqlalchemy import create_engine

data = pd.read_json('EXP-TRAINS.json')

engine = create_engine("postgresql+psycopg2://postgres:admin@localhost:5440/test_db")


# TRANFORMACIONES DEL JSON A MODELO RELACIONAL
dias_funcionamiento = pd.concat([data['trainNumber'], data['runningDays'].apply(
    pd.Series)], axis=1)  # tabla de dias rutas

trainRoute = data.explode('trainRoute').reset_index(drop=True)
train_Serie = pd.json_normalize(trainRoute['trainRoute'])
rutas = pd.concat([trainRoute['trainNumber'],  train_Serie],
                  axis=1)  # tabla de routas

train = data[['trainNumber', 'trainName', 'route']]  # tabla de trenes


#engine = create_engine("postgresql+psycopg2://postgres:@localhost:5440/WILCAR_ORTIZ_PRUEBA_TECNICA")
engine = create_engine("postgresql+psycopg2://postgres:@localhost:5440/postgres")

with engine.connect() as conn:
    print("✅ Conectado correctamente sin contraseña")
    train.to_sql('train', con=engine, if_exists='replace', index=False)
    dias_funcionamiento.to_sql('dias', con=engine, if_exists='replace', index=False)
    rutas.to_sql('rutas', con=engine, if_exists='replace', index=False)

    
#dias_funcionamiento.to_csv('dias_funcionamiento.csv', index=False)
#train.to_csv('tren.csv', index=False)
#rutas.to_csv('rutas.csv', index=False)
