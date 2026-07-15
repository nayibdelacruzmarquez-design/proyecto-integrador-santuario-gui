# El Santuario del Código Python: Arquitecto de Experiencias Visuales 🚀

Este proyecto demuestra el diseño, configuración y validación de un entorno de desarrollo integrado (IDE) altamente productivo y personalizado, específicamente optimizado para la creación de Interfaces Gráficas de Usuario (GUI) en Python de escala industrial.

Se aplica un enfoque riguroso de aislamiento, formateo automatizado y linter continuo utilizando estándares modernos.

## 🛠️ Pila Tecnológica (Stack)

*   **Intérprete:** Python 3.11+ (Optimizado para las versiones más recientes como 3.14)
*   **Framework GUI:** PySide6 (Qt for Python)
*   **Entorno Virtual:** `venv` nativo
*   **Calidad de Código:** `black` (formateador estricto) y `flake8` / `pylint` (linters)

---

## 📂 Estructura del Entregable

```text
proyecto_integrador_gui/
│
├── docs/
│   ├── informe_tecnico.md  # Matriz de decisión, justificaciones y metacognición.
│   └── capturas/           # Evidencias (Venv activo, App corriendo y Depurador).
│
├── src/
│   └── main_gui.py         # Prototipo funcional interactivo en POO.
│
├── config/
│   ├── settings.json       # Configuración automatizada de formato para VS Code.
│   └── .pylintrc           # Reglas de inspección del linter para binarios de Qt.
│
├── requirements.txt        # Dependencias exactas fijadas del proyecto.
├── setup.bat               # Automatizador industrial de entorno para Windows.
└── README.md               # Este archivo guía.
```
1. En Windows (Automatizado - Bonus de Automatización 🏆)
Para ahorrarte tiempo y configurar todo el taller digital con un solo comando, abre una consola (cmd) en la raíz del proyecto y ejecuta:

```bash
setup.bat
```
2. Ejecución de la Aplicación
Una vez inicializado y activo el entorno, corre el prototipo de validación con:

```Bash
python src/main_gui.py
```

## 🔍 Validación de Calidad de Código y Depuración
* Formateo al guardar: Gracias a la configuración en config/settings.json, tu IDE formateará el código GUI usando black automáticamente cada vez que presiones Guardar.

* Inspección estática: .pylintrc y flake8 analizarán en tiempo real la consistencia del código sin arrojar falsos positivos por la naturaleza compilada de PySide6.

* Prueba de Depuración (Debugger): Puedes validar la conexión del debugger colocando un breakpoint en el método manejador_click_boton de src/main_gui.py, ejecutando el depurador de tu IDE e interactuando con el botón de la interfaz.