"""
preparar_datos.py
-----------------
Preprocesamiento del dataset de clientes bancarios para entrenamiento de modelos
de riesgo crediticio. Incluye:
- Lectura del CSV generado
- Codificación de variables categóricas (One-Hot Encoding)
- Escalado de variables numéricas
- Separación de features y etiquetas
- División en conjunto de entrenamiento y test

Autor: Navil Kabbouch
Proyecto: RiesgoCrediticio
"""

import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

def preparar_datos(ruta_csv="data/clientes.csv", test_size=0.2, random_state=42):
    """
    Carga el dataset y devuelve X_train, X_test, y_train, y_test listos para entrenar un modelo.
    """

    # === 1️⃣ Cargar datos ===
    df = pd.read_csv(ruta_csv)
    print(f"✅ Dataset cargado: {df.shape[0]} registros, {df.shape[1]} columnas")

    # === 2️⃣ Variables categóricas a variables numéricas ===
    categóricas = ["tipo_empleo", "estado_civil", "vivienda"]
    df_encoded = pd.get_dummies(df, columns=categóricas, drop_first=True)
    print(f"✅ Variables categóricas codificadas: {len(categóricas)} columnas transformadas")

    # === 3️⃣ Separar features y etiqueta ===
    X = df_encoded.drop(columns=["nombre", "riesgo_crediticio"])  # nombre no se usa
    y = df_encoded["riesgo_crediticio"]

    # === 4️⃣ Escalar variables numéricas ===
    num_cols = ["edad", "ingresos_anuales", "antiguedad_laboral",
                "deuda_actual", "numero_tarjetas", "historial_impagos", "hijos", "plazo_meses" if "plazo_meses" in df_encoded.columns else None]
    num_cols = [c for c in num_cols if c is not None and c in X.columns]

    scaler = StandardScaler()
    X[num_cols] = scaler.fit_transform(X[num_cols])
    print(f"✅ Variables numéricas escaladas: {num_cols}")

    # === 5️⃣ División en entrenamiento y test ===
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=test_size, random_state=random_state, stratify=y
    )
    print(f"✅ Datos divididos: {len(X_train)} entrenamiento, {len(X_test)} test")

    return X_train, X_test, y_train, y_test, scaler

# === Prueba rápida del módulo ===
if __name__ == "__main__":
    X_train, X_test, y_train, y_test, scaler = preparar_datos()
    print("\nPrimeros 5 registros de entrenamiento:")
    print(X_train.head())
    print("\nPrimeros 5 etiquetas de entrenamiento:")
    print(y_train.head())