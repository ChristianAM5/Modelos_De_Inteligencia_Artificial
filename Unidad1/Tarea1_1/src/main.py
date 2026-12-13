
from pathlib import Path
import json

import joblib
import matplotlib.pyplot as plt
import pandas as pd

from sklearn.ensemble import RandomForestClassifier
from sklearn.dummy import DummyClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    ConfusionMatrixDisplay
)


# Rutas del proyecto
ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "dataset.csv"
MODELS_DIR = ROOT / "models"
OUTPUTS_DIR = ROOT / "outputs"

MODELS_DIR.mkdir(parents=True, exist_ok=True)
OUTPUTS_DIR.mkdir(parents=True, exist_ok=True)


def calcular_metricas(y_real, y_pred):
    """Calcula las métricas de clasificación de la clase fraude."""

    return {
        "accuracy": round(accuracy_score(y_real, y_pred), 4),
        "precision": round(
            precision_score(y_real, y_pred, zero_division=0), 4
        ),
        "recall": round(
            recall_score(y_real, y_pred, zero_division=0), 4
        ),
        "f1": round(
            f1_score(y_real, y_pred, zero_division=0), 4
        )
    }


def main():
    # 1. Cargar los datos
    df = pd.read_csv(DATA_PATH)

    X = df.drop(columns=["fraude"])
    y = df["fraude"]

    # 2. Dividir los datos: 80 % entrenamiento y 20 % prueba
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        stratify=y,
        random_state=42
    )

    # 3. Entrenar el modelo de referencia
    dummy = DummyClassifier(strategy="most_frequent")
    dummy.fit(X_train, y_train)

    # 4. Entrenar Random Forest
    modelo = RandomForestClassifier(
        n_estimators=200,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    )

    modelo.fit(X_train, y_train)

    # 5. Evaluar ambos modelos con los mismos datos de prueba
    pred_dummy = dummy.predict(X_test)
    pred_rf = modelo.predict(X_test)

    metricas = {
        "DummyClassifier": calcular_metricas(y_test, pred_dummy),
        "RandomForestClassifier": calcular_metricas(y_test, pred_rf),
        "informacion": {
            "total_transacciones": len(df),
            "entrenamiento": len(X_train),
            "prueba": len(X_test),
            "random_state": 42
        }
    }

    # 6. Guardar el modelo entrenado
    ruta_modelo = MODELS_DIR / "modelo.joblib"
    joblib.dump(modelo, ruta_modelo)

    # 7. Guardar las métricas en JSON
    ruta_metricas = OUTPUTS_DIR / "metrics.json"

    with open(ruta_metricas, "w", encoding="utf-8") as archivo:
        json.dump(metricas, archivo, indent=4, ensure_ascii=False)

    # 8. Generar matriz de confusión del Random Forest
    matriz = confusion_matrix(y_test, pred_rf)

    visualizacion = ConfusionMatrixDisplay(
        confusion_matrix=matriz,
        display_labels=["Legítima", "Fraude"]
    )

    visualizacion.plot(cmap="Blues", values_format="d")
    plt.title("Matriz de confusión - Random Forest")
    plt.tight_layout()

    plt.savefig(
        OUTPUTS_DIR / "matriz_confusion.png",
        dpi=150
    )
    plt.close()

    # 9. Mostrar resultados por consola
    print("\n========== RESULTADOS DE LA DEMO ==========")

    for nombre in ["DummyClassifier", "RandomForestClassifier"]:
        print(f"\n{nombre}")
        for metrica, valor in metricas[nombre].items():
            print(f"  {metrica.capitalize():<12}: {valor:.4f}")

    print("\nArchivos generados:")
    print(f"  Modelo: {ruta_modelo}")
    print(f"  Métricas: {ruta_metricas}")
    print(f"  Matriz: {OUTPUTS_DIR / 'matriz_confusion.png'}")

    print("\n===========================================")


if __name__ == "__main__":
    main()
