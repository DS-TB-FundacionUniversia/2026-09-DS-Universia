from fastapi import FastAPI
import os
import pickle
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_percentage_error
import numpy as np

# os.chdir(os.path.dirname(__file__))

app = FastAPI()

# Carga el modelo

# Enruta la landing page (endpoint /)

# Enruta la funcion al endpoint /api/v1/predict

# Enruta la funcion al endpoint /api/v1/retrain

# (Extra, apartado #4) Modelos Pydantic y endpoint POST /api/v2/predict


# No hay app.run(): la API se arranca desde un terminal, en esta carpeta, con
#     fastapi dev app_model.py
