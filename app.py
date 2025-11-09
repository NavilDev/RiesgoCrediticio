"""
app.py
------
Webapp principal para RiesgoCrediticio usando Flask.
Permite ingresar datos de un cliente y ver predicción de riesgo.
"""

from flask import Flask, render_template, request, jsonify
import pandas as pd
import joblib
import os
from src.predecir_riesgo import predecir_riesgo  # Tu función de predicción

app = Flask(__name__)

# === Ruta principal: formulario de ingreso de cliente ===
@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")  # Necesitarás crear index.html en /templates

# === Ruta para predecir riesgo ===
@app.route("/predict", methods=["POST"])
def predict():
    try:
        # Recibir datos del cliente desde JSON
        cliente = request.get_json()

        # Validar los tipos si quieres
        cliente["edad"] = int(cliente["edad"])
        cliente["ingresos_anuales"] = float(cliente["ingresos_anuales"])
        cliente["deuda_actual"] = float(cliente["deuda_actual"])
        cliente["historial_impagos"] = int(cliente["historial_impagos"])

        # Obtener predicción
        resultado = predecir_riesgo(cliente)
        return jsonify(resultado)

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True, port=5000)