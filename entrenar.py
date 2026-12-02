import pandas as pd
import joblib
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score, mean_absolute_error

# Datos de entrenamiento
datos = {
    "vivienda": [1,2,3,4,5,6,7,8],
    "numeroHabitantes": [1,2,3,4,5,6,7,8],
    "consumoMensual": [5,9,13,16,21,24,29,32]
}

df = pd.DataFrame(datos)
print(df)

# Identificación de variables
x = df[["numeroHabitantes"]] # Dato entrada
y = df["consumoMensual"] # Variable a predecir

modelo = LinearRegression() # Modelo a emplear

modelo.fit(x,y) # Entrenar el modelo

print("Pendiente", modelo.coef_[0])
print("Intercepto", modelo.intercept_)

# Asignar valor a predecir
nuevo_dato = pd.DataFrame({
    "numeroHabitantes": [10]
})

# Realizar la predicción
prediccion = modelo.predict(nuevo_dato)
print("Consumo estimado:", prediccion[0])

plt.scatter(
    x["numeroHabitantes"],
    y,
    label="Costo estimado"
)
plt.plot(
    x["numeroHabitantes"],
    modelo.predict(x),
    color="red",
    label="Línea de regresión"
)

plt.xlabel("Habitantes")
plt.ylabel("Costo")
plt.title("Regresión lineal: consumo de agua en viviendas")
plt.legend()
plt.grid()
plt.show()


# Obtener las predicciones del modelo
y_predicho = modelo.predict(x)
r2 = r2_score(y, y_predicho)
mae = mean_absolute_error(y, y_predicho)

# Mostrar los resultados de la evaluación del modelo
print("\nEvaluación del modelo")
print(f"R² (Coeficiente de determinación): {r2: 4f}")
print(f"MAE (Error absoluto medio): {mae:.4f}")


# Guardar el modelo entrenado
joblib.dump(modelo, "modelo_consumo.pkl")
print("\nModelo guardado como modelo_consumo.pkl")