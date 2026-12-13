# Bitácora de uso de IA

## 2026-12-13 · Paso 0: repositorio y entorno

**Herramienta: Claude (documentación y guía de configuración)**
- Prompt: le pasé el enunciado de la práctica y le pedí los pasos para crear el repositorio `Modelos_De_Inteligencia_Artificial/Unidad1/Tarea1_1`, usando GitHub Desktop y VS Code con entorno uv.
- Resultado: pasos para crear y publicar el repo, ejecutar `uv init` dentro de `Tarea1_1`, añadir dependencias (pandas, scikit-learn, matplotlib, joblib, pytest) y un esqueleto de bitácora.
- Decisiones propias: repositorio público; entorno uv dentro de `Tarea1_1`; README definitivo al final; paradigma supervisado por ser el más sencillo.

**Herramienta: ChatGPT (demo de aprendizaje supervisado)**
- Cambio de herramienta: se iba a usar GitHub Copilot, pero decidí usar ChatGPT. Debido a diversos problemas de modelos al iniciar sesion.
- Prompt: "Tengo un proyecto Python gestionado con uv en Unidad1/Tarea1_1 dentro de un repo de GitHub que ya usa el .gitignore estándar de Python. Voy a hacer una demo de aprendizaje supervisado con scikit-learn. ¿Qué entradas debería añadir al .gitignore y qué estructura de carpetas recomiendas (data, src, tests, models)? No crees archivos todavía, solo explícamelo."
- Resultado: propuso reglas de `.gitignore` para datos, modelos y salidas; una estructura con `data/`, `src/`, `tests/`, `models/` y `outputs/`; y un flujo básico (cargar CSV, `train_test_split`, `DecisionTreeClassifier`, `accuracy_score`, guardar modelo).

**Incidencias detectadas y ajustes:**
- `.venv/` y `.env` ya estaban cubiertos por el `.gitignore` estándar de Python, así que no los añadí.
- La respuesta terminaba con una frase incompleta sobre control de versiones de datos, sin contenido detrás.
- Propone `src/main.py`, pero `uv init` crea `main.py` en la raíz: lo moví a `src/`.
- Las reglas con ruta (`data/raw/`) solo funcionan en el `.gitignore` de `Tarea1_1`, no en el de la raíz del repo: creé uno específico en esa carpeta.

## 2026-12-13 · Paso 2: definición del alcance

**Herramienta: Claude (planificación)**
- Prompt: le pasé el enunciado del Paso 2 y le pedí que redactara el prompt para que ChatGPT generase una demo sencilla de aprendizaje supervisado.
- Resultado: un prompt con el contexto del proyecto (uv, dependencias, estructura de carpetas), el problema (clasificación binaria de fraude con datos sintéticos), los tres archivos pedidos, los requisitos (métricas, sin data leakage, pathlib, comentarios en español) y los entregables finales (comandos, resumen teórico y limitaciones).
- Decisiones propias: paradigma supervisado por ser el más directo; problema de detección de fraude, que enlaza con la práctica anterior (sector Finanzas); datos sintéticos para no depender de descargas; `DummyClassifier` como línea base para poder comparar.

**Problema y MVP**
- Problema: clasificar transacciones como fraudulentas o legítimas a partir de 6 variables numéricas.
- MVP: (1) generar `data/dataset.csv`; (2) entrenar un modelo base y un Random Forest; (3) evaluarlos con accuracy, precision, recall y F1 de la clase fraude; (4) guardar modelo y métricas; (5) validar con pruebas automáticas.

**Herramientas de IA por fase**
| Fase | Herramienta |
|---|---|
| Planificación y redacción de prompts | Claude |
| Escritura de código (datos, entrenamiento, pruebas) | ChatGPT |
| Depuración | ChatGPT (no ha sido necesaria hasta ahora) |
| Documentación (bitácora y memoria) | Claude |

## 2026-12-13 · Paso 3: desarrollo asistido

**Herramienta: ChatGPT (código de la demo)**
- Prompt: el preparado en el Paso 2 (demo supervisada de detección de fraude con scikit-learn, 5000 filas sintéticas, ~5 % de fraude, Dummy vs Random Forest, tests con pytest, sin leakage).
- Resultado: `src/generate_data.py`, `src/main.py` y `tests/test_model.py`; los comandos de ejecución; un resumen teórico (Random Forest de 200 árboles, criterio Gini, `class_weight="balanced"`, división 80/20 estratificada) y tres limitaciones.

**Resultados obtenidos (conjunto de prueba)**
| Modelo | Accuracy | Precision | Recall | F1 |
|---|---|---|---|---|
| DummyClassifier | 0.9420 | 0.0000 | 0.0000 | 0.0000 |
| RandomForestClassifier | 0.9750 | 0.8235 | 0.7241 | 0.7706 |

Pruebas: 4 superadas en 7,70 s (capturas en `docs/capturas/`).

**Incidencias detectadas y cómo las traté**
- El porcentaje de fraude pedido era ~5 % y salió 5,82 % (291 de 5000). Probable causa: el parámetro `flip_y=0.01` de `make_classification` altera aleatoriamente etiquetas. Lo di por válido porque no afecta a la lógica.
- ChatGPT describió las pruebas como: CSV, carga del modelo, forma de la predicción y RF > Dummy. La implementación fusiona carga y predicción en una sola prueba y añade una comprobación del tipo de modelo (RandomForest). Siguen siendo 4 pruebas con cobertura equivalente.
- Las pruebas ejecutan `generate_data.py` y `main.py` en un fixture de sesión, así que cada `pytest` regenera el dataset y reentrena el modelo. Ventaja: no dependen de ejecuciones previas. Inconveniente: son más lentas y sobrescriben archivos.
- Verifiqué su afirmación sobre la accuracy engañosa: el Dummy llega al 94,2 % sin detectar ningún fraude, coherente con un 5,8 % de fraude.

**Decisiones de diseño propias**
- No ajustar hiperparámetros ni usar validación cruzada, para mantener la demo simple y explicable.
- Versionar `data/dataset.csv`, `pyproject.toml` y `uv.lock`; ignorar modelos y salidas, que se regeneran con los comandos.
- Guardar capturas y métricas en `docs/` porque `outputs/` no se versiona.

**Lecciones aprendidas**
- La accuracy sola engaña con clases desbalanceadas; el F1 de la clase fraude es la métrica relevante.
- El Random Forest detecta ~72 % de los fraudes (recall 0,7241): en un caso real, el resto de fraudes pasarían inadvertidos.

## 2026-12-13 · Paso 4: verificación en clon limpio

**Herramienta: ChatGPT (depuración)**
- Prueba: borré el repositorio local y lo clonó de nuevo para comprobar que la demo se reproduce desde cero.
- Error: `uv sync` y `uv run python src/generate_data.py` fallaban con `Failed to build tarea1-1 ... Expected a Python module at: src\tarea1_1\__init__.py`.
- Por qué no apareció antes: explicación más probable, que el entorno `.venv` original ya existía y los scripts se ejecutaban directamente. Solo al sincronizar desde cero `uv` intentó construir el proyecto como paquete Python.
- Prompt: pegué el error completo a ChatGPT.
- Resultado: diagnosticó que `uv` trataba el proyecto como un paquete instalable y recomendó añadir `[tool.uv]` con `package = false` en `pyproject.toml`, sin crear `__init__.py` ni reestructurar nada.
- Corrección: apliqué el cambio, volví a clonar y todo funcionó (`uv sync`, generación de datos, entrenamiento y 4 pruebas superadas en 7,16 s). Capturas en `docs/capturas/04_clon_limpio.png` y `05_clon_limpio.png`.
- Lección: probar en un clon limpio detecta fallos de reproducibilidad que un entorno ya montado oculta. Ni la IA ni las pruebas unitarias lo habían detectado.