import pandas as pd
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, confusion_matrix
import joblib

# Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
MODELS_DIR = BASE_DIR / "models"
MODELS_DIR.mkdir(exist_ok=True)

def cargar_datos():
    archivo = DATA_DIR / "transacciones_fraude.xlsx"
    df = pd.read_excel(archivo, engine="openpyxl")
    return df

def preparar_datos(df):
    df = pd.get_dummies(df, columns=["tipo_transaccion", "pais"], drop_first=True)

    X = df.drop(columns=["fraude", "fecha"])
    y = df["fraude"]

    # Guardar columnas usadas
    columnas = X.columns
    joblib.dump(columnas, MODELS_DIR / "columnas_modelo.pkl")

    return X, y

def entrenar_modelo(X, y):
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42, stratify=y
    )

    modelo = RandomForestClassifier(
        n_estimators=200,
        max_depth=10,
        random_state=42,
        class_weight="balanced"
    )

    modelo.fit(X_train, y_train)

    y_pred = modelo.predict(X_test)

    print("\n📊 REPORTE DE CLASIFICACIÓN")
    print(classification_report(y_test, y_pred))

    print("\n🧮 MATRIZ DE CONFUSIÓN")
    print(confusion_matrix(y_test, y_pred))

    return modelo

def guardar_modelo(modelo):
    archivo = MODELS_DIR / "modelo_fraude.pkl"
    joblib.dump(modelo, archivo)
    print(f"\nModelo guardado en: {archivo}")

if __name__ == "__main__":
    df = cargar_datos()
    X, y = preparar_datos(df)
    modelo = entrenar_modelo(X, y)
    guardar_modelo(modelo)
