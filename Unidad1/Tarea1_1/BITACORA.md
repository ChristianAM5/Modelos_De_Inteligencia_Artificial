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