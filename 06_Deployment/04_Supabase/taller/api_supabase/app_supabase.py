from fastapi import FastAPI
import os
import pickle
import numpy as np
import pandas as pd
import psycopg
from psycopg.rows import dict_row
from dotenv import load_dotenv

os.chdir(os.path.dirname(__file__))

# Lee el fichero .env (solo en local). En Render la variable se define en "Environment".
load_dotenv()
DATABASE_URL = os.environ.get('DATABASE_URL')

app = FastAPI()

# Carga el modelo una sola vez al arrancar la app
with open('ad_model.pkl', 'rb') as f:
    model = pickle.load(f)


def get_connection():
    """Abre una conexión nueva con la base de datos de Supabase."""
    return psycopg.connect(DATABASE_URL, sslmode='require')


# Los endpoints son funciones normales (def), no async def: psycopg.connect es bloqueante
# y FastAPI ejecuta las funciones def en un hilo aparte para no frenar al resto.

@app.get('/')
def hello():
    return "Bienvenido a mi API del modelo advertising (con histórico en Supabase)"


@app.get('/api/v1/predict')
def predict(tv: float | None = None, radio: float | None = None, newspaper: float | None = None):
    values = {'tv': tv, 'radio': radio, 'newspaper': newspaper}
    missing = [name for name, val in values.items() if val is None]

    # Los valores que faltan se pasan al modelo como NaN y los imputa el pipeline
    input_data = pd.DataFrame({name: [np.nan if val is None else val] for name, val in values.items()})
    prediction = float(model.predict(input_data)[0])

    # Guarda la petición y la predicción en la tabla predictions.
    # Los valores que faltan son None, que psycopg guarda como NULL.
    query = """
        INSERT INTO predictions (tv, radio, newspaper, prediction)
        VALUES (%s, %s, %s, %s)
        RETURNING id;
    """
    # Al salir del with, psycopg hace commit (o rollback si hay error) y cierra la conexión
    with get_connection() as conn:
        with conn.cursor() as cursor:
            cursor.execute(query, (tv, radio, newspaper, prediction))
            new_id = cursor.fetchone()[0]

    response = {'id': new_id, 'predictions': prediction}
    if missing:
        response['warning'] = f"Missing values imputed for: {', '.join(missing)}"
    return response


@app.get('/api/v1/history')
def history(limit: int = 10):
    query = """
        SELECT id, created_at, tv, radio, newspaper, prediction
        FROM predictions
        ORDER BY created_at DESC
        LIMIT %s;
    """
    with get_connection() as conn:
        # dict_row devuelve cada fila como un diccionario {columna: valor}
        with conn.cursor(row_factory=dict_row) as cursor:
            cursor.execute(query, (limit,))
            rows = cursor.fetchall()

    # FastAPI convierte solo created_at (un datetime) a texto en formato ISO
    return rows


# No hay app.run(): la API se arranca desde un terminal, en esta carpeta, con
#     fastapi dev app_supabase.py
