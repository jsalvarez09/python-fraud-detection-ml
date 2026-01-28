# 🏦 Fraud Detection API – Machine Learning

Sistema de **detección de fraude bancario** desarrollado con **Python y Machine Learning**, que permite evaluar transacciones en tiempo real mediante una **API REST**.

El proyecto simula un caso real utilizado en entidades financieras para identificar transacciones sospechosas a partir de variables como monto, hora, país y tipo de transacción.

---

## 🎯 Objetivo del proyecto

- Construir un modelo de Machine Learning para detección de fraude
- Exponer el modelo como una **API REST** usando FastAPI
- Permitir la evaluación de transacciones en tiempo real
- Simular un flujo similar al usado en bancos y fintechs

---

## 🧠 Tecnologías utilizadas

- Python 3.10
- Pandas – procesamiento de datos
- Scikit-learn – entrenamiento del modelo
- FastAPI – creación de la API
- Uvicorn – servidor ASGI
- Joblib – serialización del modelo
- OpenPyXL – manejo de archivos Excel

---

## 📂 Estructura del proyecto

python-fraud-detection-ml/
│
├── data/ # Dataset de transacciones
│ └── transacciones.xlsx
│
├── models/ # Modelo entrenado
│ └── modelo_fraude.pkl
│
├── reports/ # Reportes generados
│
├── src/
│ ├── api.py # API REST (FastAPI)
│ ├── main.py # Entrenamiento del modelo
│ ├── predict.py # Predicciones locales
│ ├── create_dataset.py # Generación de dataset
│ └── init.py
│
├── requirements.txt
├── README.md
└── .gitignore

---
## 👨‍💻 Autor

**Sebastián Álvarez**  
Desarrollador Junior | Python | Machine Learning  


📍 Colombia  
🐙 GitHub: https://github.com/jsalvarez09  
📧 Contacto: sebasalvare9707@gmail.com


