"""Módulo principal para la validación del entorno de desarrollo GUI.

Diseñado bajo estándares PEP 8 con estructura de Programación Orientada a Objetos.
"""

import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel, QPushButton
from PySide6.QtCore import Qt


class MainWindowSantuario(QMainWindow):
    """Clase de la ventana principal que hereda de QMainWindow."""

    def __init__(self) -> None:
        """Inicializa la interfaz gráfica y configura sus componentes."""
        super().__init__()

        # Configuración de la Ventana Principal (Sanity Check)
        self.setWindowTitle("Entorno Validado por Nayib de la Cruz Márquez")
        self.setMinimumSize(450, 200)

        # Contenedor central y layout
        widget_central = QWidget()
        layout = QVBoxLayout()
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)

        # Widget 1: Label con texto de bienvenida dinámico
        self.label_bienvenida = QLabel(
            "🚀 Arquitecto de Entornos: Listo para el Desarrollo Visual"
        )
        self.label_bienvenida.setStyleSheet(
            "font-size: 14px; font-weight: bold; color: #ECEFF4; padding: 10px;"
        )
        self.label_bienvenida.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.addWidget(self.label_bienvenida)

        # Widget 2: Button interactivo
        self.boton_interaccion = QPushButton("Validar Conexión de Eventos")
        self.boton_interaccion.setCursor(Qt.CursorShape.PointingHandCursor)
        self.boton_interaccion.setStyleSheet(
            "background-color: #88C0D0; color: #2E3440; font-weight: bold; padding: 8px 15px;"
        )

        # Conexión del evento Click al Slot (Manejador de Eventos)
        self.boton_interaccion.clicked.connect(self.manejador_click_boton)
        layout.addWidget(self.boton_interaccion)

        # Configuración final del layout en la ventana
        widget_central.setLayout(layout)
        self.setCentralWidget(widget_central)

    def manejador_click_boton(self) -> None:
        """Manejador de eventos (Slot) para la interacción del botón."""
        # NOTA PARA EVALUACIÓN: Colocar un Breakpoint en la línea de abajo para validar el Debugger
        nuevo_texto = "¡Entorno Sincronizado Correctamente! Estado: 200 OK"
        self.label_bienvenida.setText(nuevo_texto)
        self.boton_interaccion.setEnabled(False)
        self.boton_interaccion.setText("Conexión Exitosa")


if __name__ == "__main__":
    # Inicialización de la aplicación de escritorio Qt
    app = QApplication(sys.argv)

    # Aplicación de una hoja de estilos oscura global (Ergonomía Cognitiva)
    app.setStyleSheet("QMainWindow { background-color: #2E3440; }")

    ventana = MainWindowSantuario()
    ventana.show()
    sys.exit(app.exec())