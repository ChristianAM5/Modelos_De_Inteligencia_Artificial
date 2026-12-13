
from pathlib import Path
import json
import subprocess
import sys

import joblib
import pandas as pd
import pytest


ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture(scope="session", autouse=True)
def preparar_proyecto():
    """Genera los datos y entrena los modelos antes de las pruebas."""

    subprocess.run(
        [sys.executable, str(ROOT / "src" / "generate_data.py")],
        cwd=ROOT,
        check=True
    )

    subprocess.run(
        [sys.executable, str(ROOT / "src" / "main.py")],
        cwd=ROOT,
        check=True
    )


def test_csv_contiene_columna_objetivo():
    """Comprueba que el dataset contiene la etiqueta fraude."""

    df = pd.read_csv(ROOT / "data" / "dataset.csv")

    assert "fraude" in df.columns
    assert set(df["fraude"].unique()) == {0, 1}


def test_modelo_se_carga_y_predice():
    """Comprueba que el modelo guardado funciona."""

    df = pd.read_csv(ROOT / "data" / "dataset.csv")
    X = df.drop(columns=["fraude"])

    modelo = joblib.load(ROOT / "models" / "modelo.joblib")

    predicciones = modelo.predict(X.head(10))

    assert predicciones.shape == (10,)
    assert set(predicciones).issubset({0, 1})


def test_modelo_guardado_es_random_forest():
    """Comprueba que se ha guardado un clasificador Random Forest."""

    from sklearn.ensemble import RandomForestClassifier

    modelo = joblib.load(ROOT / "models" / "modelo.joblib")

    assert isinstance(modelo, RandomForestClassifier)


def test_random_forest_supera_dummy_en_f1():
    """Comprueba que Random Forest mejora la detección de fraude."""

    ruta_metricas = ROOT / "outputs" / "metrics.json"

    with open(ruta_metricas, encoding="utf-8") as archivo:
        metricas = json.load(archivo)

    f1_dummy = metricas["DummyClassifier"]["f1"]
    f1_rf = metricas["RandomForestClassifier"]["f1"]

    assert f1_rf > f1_dummy
