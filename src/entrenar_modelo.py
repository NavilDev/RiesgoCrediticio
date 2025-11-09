"""
entrenar_modelo.py
-----------------
Entrenamiento de una red neuronal para predecir el riesgo crediticio
de clientes bancarios utilizando datos generados y preprocesados.

Autor: Navil Kabbouch
Proyecto: RiesgoCrediticio
"""

import os
import joblib
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout
from tensorflow.keras.callbacks import EarlyStopping
from preparar_datos import preparar_datos

# === 1️⃣ Cargar datos preprocesados ===
X_train, X_test, y_train, y_test, scaler = preparar_datos()

# === 2️⃣ Definir arquitectura de la red neuronal ===
input_dim = X_train.shape[1]

model = Sequential([
    Dense(64, input_dim=input_dim, activation='relu'),
    Dropout(0.3),
    Dense(32, activation='relu'),
    Dropout(0.2),
    Dense(1, activation='sigmoid')
])

# === 3️⃣ Compilar el modelo ===
model.compile(
    loss='binary_crossentropy',
    optimizer='adam',
    metrics=['accuracy']
)

model.summary()

# === 4️⃣ Early Stopping ===
early_stop = EarlyStopping(
    monitor='val_loss',
    patience=10,
    restore_best_weights=True
)

# === 5️⃣ Entrenar el modelo ===
history = model.fit(
    X_train, y_train,
    epochs=100,
    batch_size=32,
    validation_split=0.2,
    callbacks=[early_stop],
    verbose=1
)

# === 6️⃣ Evaluar modelo ===
loss, accuracy = model.evaluate(X_test, y_test, verbose=0)
print(f"\n✅ Precisión en test: {accuracy:.4f}, Loss: {loss:.4f}")

# === 7️⃣ Guardar modelo y scaler ===
os.makedirs("models", exist_ok=True)
modelo_path = "models/modelo_riesgo_crediticio.h5"
model.save(modelo_path)
print(f"✅ Modelo guardado en: {os.path.abspath(modelo_path)}")

scaler_path = "models/scaler_riesgo_crediticio.pkl"
joblib.dump(scaler, scaler_path)
print(f"✅ Scaler guardado en: {os.path.abspath(scaler_path)}")

# === 8️⃣ Guardar columnas finales para predicción futura ===
columnas_path = "models/columnas_X.pkl"
joblib.dump(list(X_train.columns), columnas_path)
print(f"✅ Columnas de features guardadas en: {os.path.abspath(columnas_path)}")