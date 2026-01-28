import pandas as pd
import numpy as np
from pathlib import Path
from datetime import datetime, timedelta
import random

# Rutas del proyecto
BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATA_DIR.mkdir(exist_ok=True)

def generar_transacciones(n=1000):
    np.random.seed(42)

    transacciones = []

    for _ in range(n):
        monto = round(np.random.exponential(scale=200000), 2)
        tipo = random.choice(["COMPRA", "TRANSFERENCIA", "RETIRO"])
        pais = random.choice(["CO", "CO", "CO", "US", "MX", "BR"])
        hora = random.randint(0, 23)
        fecha = datetime.now() - timedelta(days=random.randint(0, 60))

        # Regla simple de fraude (simulada)
        fraude = 1 if (
            monto > 1000000 or
            (pais != "CO" and monto > 500000) or
            hora >= 23 or hora <= 4
        ) else 0

        transacciones.append({
            "fecha": fecha,
            "monto": monto,
            "tipo_transaccion": tipo,
            "pais": pais,
            "hora": hora,
            "fraude": fraude
        })

    return pd.DataFrame(transacciones)

def guardar_dataset(df):
    archivo = DATA_DIR / "transacciones_fraude.xlsx"
    df.to_excel(archivo, index=False)
    print(f"Dataset generado correctamente en: {archivo}")

if __name__ == "__main__":
    df = generar_transacciones(1500)
    guardar_dataset(df)
