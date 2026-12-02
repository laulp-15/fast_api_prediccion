# Predicción de Consumo de Agua

## Descripción
Proyecto de Machine Learning que utiliza regresión lineal para estimar el consumo mensual de agua de una vivienda según el número de habitantes.

El modelo se entrena utilizando datos de ejemplo y posteriormente se integra con una API desarrollada en FastAPI para realizar predicciones.

## Tecnologías utilizadas
- Python
- Pandas
- Scikit-learn
- Matplotlib
- Joblib
- FastAPI
- Uvicorn

## Funcionamiento
1. Se definen los datos de entrenamiento.
2. Se utiliza el número de habitantes como variable de entrada y el consumo mensual como variable a predecir.
3. Se entrena un modelo de regresión lineal.
4. Se evalúa el modelo utilizando R² y MAE.
5. Se genera una gráfica con los datos y la línea de regresión.
6. Se guarda el modelo entrenado en el archivo `modelo_consumo.pkl`.
7. FastAPI carga el modelo y permite realizar predicciones mediante una petición POST.

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/laulp-15/fast_api_prediccion.git
```

Ingresar a la carpeta del proyecto:

```bash
cd FastApiPrediccion
```

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activar el entorno virtual en Windows:

```bash
.venv\Scripts\activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecutar el proyecto

Primero, ejecutar el archivo de entrenamiento para generar el modelo:

```bash
python entrenamiento.py
```

Después, iniciar la API:

```bash
uvicorn main:app --reload
```

## Endpoints

| Método | Endpoint | Descripción |
|---|---|---|
| GET | `/` | Verificar que la API funciona. |
| POST | `/predecir` | Realizar una predicción del consumo mensual. |

## Ejemplo de petición

Enviar una petición POST a `/predecir` con el siguiente JSON:

```json
{
    "numeroHabitantes": 10
}
```

Respuesta esperada:

```json
{
    "numeroHabitantes": 10,
    "consumo_mensual": 40.07
}
```

## Documentación de la API

FastAPI permite consultar y probar los endpoints desde Swagger UI:

```text
http://127.0.0.1:8000/docs
```

## Autor
Laura Ulloa
Proyecto académico desarrollado como ejercicio de Machine Learning e integración de modelos predictivos con FastAPI.