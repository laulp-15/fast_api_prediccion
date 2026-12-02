from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

# 1. Crear la API
app = FastAPI(
    title="API Prediccion de Consumo de Agua",
    description="API que utiliza un modelo de Machine Learning",
    version="1.0"
)

# 2. Cargar el modelo entrenado
modelo = joblib.load("modelo_consumo.pkl")
print("Modelo entrenado cargado correctamente")
print("Variables del modelo cargado:", modelo.feature_names_in_)

# 3. Definir los datos de entrada
class DatosEntrada(BaseModel):
    numeroHabitantes: int

# 4. Ruta principal
@app.get("/")
def inicio():
    return {"mensaje": "API de prediccion funcionando"}

# 5. Ruta de predicción
@app.post("/predecir")
def predecir(datos: DatosEntrada):
    entrada = pd.DataFrame({"numeroHabitantes": [datos.numeroHabitantes]})
    prediccion = modelo.predict(entrada)[0]
    return {
        "numeroHabitantes": datos.numeroHabitantes,
        "consumo_mensual": round(float(prediccion), 2)
    }
