# Tarea 1.1 · Detección de fraude con aprendizaje supervisado

**Asignatura:** Modelos de Inteligencia Artificial (MIA) · **Autor:** Christian Alvarez Martinez
**Repositorio:** https://github.com/ChristianAM5/Modelos_De_Inteligencia_Artificial

## 1. Repositorio y aspectos básicos

Demo pequeña de **aprendizaje supervisado** que clasifica transacciones como fraudulentas o legítimas, desarrollada con apoyo de herramientas de IA. Todo el trabajo, incluida la bitácora completa (`BITACORA.md`), está versionado en GitHub.

```
Modelos_De_Inteligencia_Artificial/
└── Unidad1/
    └── Tarea1_1/
        ├── src/            generate_data.py, main.py
        ├── tests/          test_model.py
        ├── data/           dataset.csv (sintético)
        ├── models/         modelo.joblib (se regenera, no se versiona)
        ├── outputs/        métricas y matriz de confusión (se regeneran, no se versionan)
        ├── docs/capturas/  evidencias de ejecución
        ├── BITACORA.md
        ├── pyproject.toml / uv.lock
        └── README.md
```

### Requisitos e instalación

- Python (probado con 3.14.8) y [uv](https://docs.astral.sh/uv/).
- Dependencias: pandas, scikit-learn, matplotlib, joblib y pytest (desarrollo), gestionadas por `uv`.

```bash
git clone https://github.com/[TU_USUARIO]/Modelos_De_Inteligencia_Artificial.git
cd Modelos_De_Inteligencia_Artificial/Unidad1/Tarea1_1
uv sync
```

### Ejecución de la demo

```bash
uv run python src/generate_data.py   # genera data/dataset.csv
uv run python src/main.py            # entrena, evalúa y guarda modelo y resultados
uv run pytest tests/ -v              # ejecuta las 4 pruebas
```

## 2. Investigación de herramientas

Se usaron dos herramientas en categorías distintas. GitHub Copilot se evaluó al principio y se descartó por decisión propia debido a problemas de modelos al iniciar la nueva cuenta.

| | **Claude** (Anthropic) | **ChatGPT** (OpenAI) |
|---|---|---|
| **Categoría** | Asistente conversacional para planificación y documentación | Asistente conversacional para generación de código y pruebas |
| **Propósito** | Guiar la configuración, redactar prompts, bitácora, tablas y README | Generar el código de la demo, los tests y depurar errores |
| **Integración** | Chat web. No accede al repositorio ni al entorno: el autor copia los resultados | Chat web. El autor copia el código a VS Code y pega de vuelta los errores |
| **Ventajas observadas** | Pasos concretos con comandos exactos; documentos ajustados a la estructura del enunciado; redacción coherente a partir de los resultados reales | Código completo y funcional a la primera (4 pruebas superadas); explicó el algoritmo y las limitaciones; diagnosticó correctamente el error de empaquetado |
| **Limitaciones / riesgos** | No ejecuta el código ni ve el repositorio, así que depende de lo que se le pegue. Los datos que deduce (p. ej. la matriz de confusión) hay que verificarlos | Respuesta inicial con una frase cortada y contenido ajeno al tema. Sugirió reglas redundantes en `.gitignore` y no anticipó el fallo de reproducibilidad |
| **Riesgos comunes** | Todo lo escrito en el chat se envía a servidores externos: no se incluyeron credenciales ni datos sensibles. Pueden producir respuestas incorrectas con apariencia de seguridad, por lo que todo se ejecutó y comprobó | |

## 3. Alcance y paradigma

**Problema:** detectar transacciones fraudulentas a partir de seis variables numéricas. **MVP:** (1) generar el dataset, (2) entrenar un modelo base y un Random Forest, (3) evaluarlos con accuracy, precision, recall y F1 de la clase fraude, (4) guardar modelo y métricas, (5) validar con pruebas automáticas.

**Paradigma:** aprendizaje supervisado (clasificación binaria con datos etiquetados).

- **Datos:** 5000 transacciones sintéticas (`make_classification`), 291 fraudulentas (5,82 %). Variables: `importe`, `hora_transaccion`, `frecuencia_operaciones`, `distancia_ubicacion`, `antiguedad_cuenta`, `indice_riesgo`. Etiqueta: `fraude` (0/1).
- **Algoritmo:** `RandomForestClassifier` (200 árboles, votación), criterio Gini y `class_weight="balanced"` para compensar el desbalance. Línea base: `DummyClassifier`.
- **Entrenamiento:** división 80/20 estratificada. El modelo solo se ajusta con el conjunto de entrenamiento, y el de prueba se usa únicamente para evaluar (sin *data leakage*).

| Modelo | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| DummyClassifier | 0.9420 | 0.0000 | 0.0000 | 0.0000 |
| RandomForestClassifier | 0.9750 | 0.8235 | 0.7241 | 0.7706 |

La accuracy engaña: el Dummy alcanza el 94,2 % sin detectar ningún fraude. La métrica relevante es el F1 de la clase fraude.

| Fase | Herramienta |
|---|---|
| Planificación y prompts | Claude |
| Código (datos, entrenamiento, tests) | ChatGPT |
| Depuración | ChatGPT |
| Documentación | Claude |

## 4. Bitácora de uso de IA (resumen)

La bitácora completa, con prompts y resultados, está en [`BITACORA.md`](BITACORA.md).

| Fase | Tarea delegada | Incidencia / decisión propia |
|---|---|---|
| Paso 0 | Claude: pasos para repo, uv y estructura | Repo público, entorno dentro de `Tarea1_1`, README al final |
| Paso 0 | ChatGPT: `.gitignore` y estructura | `.venv/` y `.env` ya estaban en el `.gitignore` estándar; la respuesta terminaba con una frase incompleta; `main.py` movido a `src/`; `.gitignore` propio en `Tarea1_1` para que funcionen las rutas |
| Paso 2 | Claude: prompt para la demo | Elegí fraude supervisado (enlaza con la práctica anterior) y Dummy como línea base |
| Paso 3 | ChatGPT: código y tests | Fraude 5,82 % frente al 5 % pedido (probable efecto de `flip_y`); las pruebas regeneran datos y modelo en cada ejecución, lo mantuve por simplicidad; sin ajuste de hiperparámetros para mantener la demo explicable |
| Paso 4 | ChatGPT: depurar error | En un clon limpio `uv sync` fallaba (`Expected a Python module at: src\tarea1_1\__init__.py`). Corregido con `[tool.uv] package = false` en `pyproject.toml` |

**Lecciones aprendidas:** la IA acelera la escritura de código y documentos, pero no detectó el fallo de reproducibilidad: lo encontró la prueba en un clon limpio. Las métricas y los datos se comprobaron ejecutando, no confiando en la explicación. Y con clases desbalanceadas la accuracy no sirve como métrica principal.

## 5. Verificación y demostración

Ejecución original (generación, entrenamiento y pruebas): métricas, matriz de confusión y 4 pruebas superadas.

<img src="docs/capturas/01_ejecucion_terminal.png" width="650">

<img src="docs/capturas/02_matriz_confusion.png" width="380">

Métricas en bruto: [`docs/capturas/03_metrics.json`](docs/capturas/03_metrics.json).

Verificación desde cero: se borró el repositorio local, se clonó de nuevo y se repitió todo el proceso (instalación con `uv sync`, generación, entrenamiento y pruebas).

<img src="docs/capturas/04_clon_limpio.png" width="650">

<img src="docs/capturas/05_clon_limpio.png" width="650">

**Limitaciones:** datos sintéticos que no reflejan fraude real; sin optimización de hiperparámetros ni validación cruzada; con un recall de 0,72 se escaparía en torno al 28 % de los fraudes.