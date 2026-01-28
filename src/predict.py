import pandas as pd
import joblib
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
MODELS_DIR = BASE_DIR / "models"

def cargar_modelo():
    modelo = joblib.load(MODELS_DIR / "modelo_fraude.pkl")
    columnas = joblib.load(MODELS_DIR / "columnas_modelo.pkl")
    return modelo, columnas

def preparar_transaccion(transaccion, columnas):
    df = pd.DataFrame([transaccion])

    for col in columnas:
        if col not in df.columns:
            df[col] = 0

    return df[columnas]

def predecir_fraude(transaccion):
    modelo, columnas = cargar_modelo()
    X = preparar_transaccion(transaccion, columnas)

    pred = modelo.predict(X)[0]
    prob = modelo.predict_proba(X)[0][1]

    return pred, prob

if __name__ == "__main__":
    nueva_transaccion = {
        "monto": 1500000,
        "hora": 2,
        "tipo_transaccion_TRANSFERENCIA": 1,
        "pais_US": 1
    }

    pred, prob = predecir_fraude(nueva_transaccion)

    print("\n🔍 RESULTADO DE LA EVALUACIÓN")
    print(f"Fraude detectado: {'SÍ' if pred == 1 else 'NO'}")
    print(f"Probabilidad de fraude: {prob:.2%}")
