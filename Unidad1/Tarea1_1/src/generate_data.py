
from pathlib import Path

import pandas as pd
from sklearn.datasets import make_classification


# Ruta raíz del proyecto
ROOT = Path(__file__).resolve().parents[1]
DATA_DIR = ROOT / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

# Generamos datos sintéticos de transacciones
X, y = make_classification(
    n_samples=5000,
    n_features=6,
    n_informative=4,
    n_redundant=1,
    n_repeated=0,
    n_classes=2,
    weights=[0.95, 0.05],
    class_sep=1.5,
    flip_y=0.01,
    random_state=42
)

# Nombres descriptivos de las variables
columnas = [
    "importe",
    "hora_transaccion",
    "frecuencia_operaciones",
    "distancia_ubicacion",
    "antiguedad_cuenta",
    "indice_riesgo"
]

df = pd.DataFrame(X, columns=columnas)
df["fraude"] = y

# Guardamos el dataset
ruta_csv = DATA_DIR / "dataset.csv"
df.to_csv(ruta_csv, index=False)

print("Dataset generado correctamente.")
print(f"Archivo: {ruta_csv}")
print(f"Número de transacciones: {len(df)}")
print(f"Transacciones fraudulentas: {df['fraude'].sum()}")
print(f"Porcentaje de fraude: {df['fraude'].mean() * 100:.2f}%")
