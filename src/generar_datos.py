import os
from faker import Faker
import pandas as pd
import random

# Inicializamos Faker
fake = Faker('es_ES')

def generar_cliente():
    edad = random.randint(18, 70)
    ingresos = round(random.uniform(12000, 120000), 2)
    deuda_actual = round(random.uniform(0, 80000), 2)
    historial_impagos = random.randint(0, 10)
    tipo_empleo = random.choice(['Indefinido', 'Temporal', 'Autónomo', 'Desempleado'])
    estado_civil= random.choice(['Soltero', 'Casado', 'Divorciado', 'Viudo'])
    vivienda = random.choice(['Propia', 'Alquilada', 'Familiar', 'Otra'])

    # Probabilidad de riesgo simplificada
    prob_riesgo = (deuda_actual / (ingresos + 1)) * 2 + historial_impagos * 0.1
    riesgo_crediticio = 1 if prob_riesgo > random.uniform(0.5, 1.5) else 0

    return {
        "nombre": fake.name(),
        "edad": edad,
        "ingresos_anuales": ingresos,
        "deuda_actual": deuda_actual,
        "historial_impagos": historial_impagos,
        "tipo_empleo": tipo_empleo,
        "estado_civil": estado_civil,
        "vivienda": vivienda,   
        "riesgo_crediticio": riesgo_crediticio

    }

def generar_dataset(n_clientes=500, ruta_salida=None):
    """
    Genera un CSV con clientes ficticios.
    """
    # Si no se proporciona ruta, creamos en la carpeta 'data' de la raíz del proyecto
    if ruta_salida is None:
        ruta_salida = os.path.join(os.getcwd(), "data", "clientes.csv")

    # Crear carpeta si no existe
    os.makedirs(os.path.dirname(ruta_salida), exist_ok=True)

    # Generar datos
    clientes = [generar_cliente() for _ in range(n_clientes)]
    df = pd.DataFrame(clientes)

    # Guardar CSV
    df.to_csv(ruta_salida, index=False, encoding='utf-8')

    print(f"✅ Dataset generado y guardado en: {os.path.abspath(ruta_salida)}")
    return df

if __name__ == "__main__":
    generar_dataset(500)