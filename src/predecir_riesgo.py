"""
predecir_riesgo.py
------------------
Predicción del riesgo crediticio de un cliente bancario utilizando un modelo
entrenado de red neuronal.

Autor: Navil Kabbouch
Proyecto: RiesgoCrediticio
"""

import os
import pandas as pd
import joblib
from tensorflow.keras.models import load_model

# === 1️⃣ Cargar modelo, scaler y columnas usadas en entrenamiento ===
modelo_path = os.path.join("models", "modelo_riesgo_crediticio.h5")
scaler_path = os.path.join("models", "scaler_riesgo_crediticio.pkl")
columnas_path = os.path.join("models", "columnas_X.pkl")  # columnas guardadas en entrenamiento

try:
    model = load_model(modelo_path)
    scaler = joblib.load(scaler_path)
    columnas_X = joblib.load(columnas_path)
    print("✅ Modelo, scaler y columnas cargados correctamente.")
except Exception as e:
    print(f"❌ Error al cargar modelo/scaler/columnas: {e}")
    exit(1)

# === 2️⃣ Función para predecir el riesgo de un cliente ===
def predecir_riesgo(cliente_dict):
    """
    Recibe un diccionario con los datos del cliente y devuelve el riesgo estimado.
    """
    df = pd.DataFrame([cliente_dict])

    # Separar columnas numéricas
    numericas = ["edad", "ingresos_anuales",
                 "deuda_actual",  "historial_impagos"]

    # 1️⃣ Codificar variables categóricas
    df_encoded = pd.get_dummies(df)

    # 2️⃣ Asegurar todas las columnas que tenía el modelo
    for col in columnas_X:
        if col not in df_encoded:
            df_encoded[col] = 0

    # 3️⃣ Reordenar columnas según el orden original
    df_encoded = df_encoded[columnas_X]

    # 4️⃣ Escalar columnas numéricas
    df_encoded[numericas] = scaler.transform(df_encoded[numericas])

    # 5️⃣ Predecir con el modelo
    prob = model.predict(df_encoded)[0][0]

    # 6️⃣ Determinar resultado
    resultado = "Riesgo ALTO" if prob >= 0.5 else "Riesgo BAJO"
    return {
        "probabilidad": float(prob),
        "riesgo": resultado
    }

# === 3️⃣ Ejemplo de uso ===
if __name__ == "__main__":
    # Cliente ficticio
    cliente_nuevo = {
        "edad": 35,
        "ingresos_anuales": 45000,
        "deuda_actual": 5000,
        "historial_impagos": 1,
        "tipo_empleo": "Indefinido",
        "estado_civil": "Casado",
        "vivienda": "Propia"
    }

    resultado = predecir_riesgo(cliente_nuevo)
    print(f"\nPredicción del cliente:\n{resultado}")