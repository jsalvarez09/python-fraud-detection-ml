from fastapi import FastAPI
import joblib
import pandas as pd
from pathlib import Path

app = FastAPI(
    title="Fraud Detection API",
    description="API para detección de fraude bancario usando Machine Learning",
    version="1.0"
)

# Ruta base del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent

# Cargar modelo entrenado
modelo_path = BASE_DIR / "models" / "modelo_fraude.pkl"
modelo = joblib.load(modelo_path)

@app.post("/predict")
def predecir_fraude(transaccion: dict):
    """
    Recibe una transacción bancaria y retorna
    si es fraude y la probabilidad asociada
    """

    df = pd.DataFrame([transaccion])

    probabilidad = modelo.predict_proba(df)[0][1]
    fraude = probabilidad >= 0.5

    return {
        "fraude": bool(fraude),
        "probabilidad": round(probabilidad * 100, 2)
    }
