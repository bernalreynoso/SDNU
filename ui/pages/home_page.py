"""
===============================================================================
SDNU

Pantalla principal del sistema.
===============================================================================
"""

from PySide6.QtCore import Qt

from PySide6.QtWidgets import (

    QWidget,

    QLabel,

    QVBoxLayout

)


class HomePage(QWidget):

    def __init__(self):

        super().__init__()

        self.crear_interfaz()

    # =================================================================

    def crear_interfaz(self):

        layout = QVBoxLayout()

        titulo = QLabel("SDNU")

        titulo.setAlignment(Qt.AlignCenter)

        titulo.setStyleSheet("""

            font-size:40px;

            font-weight:bold;

        """)

        subtitulo = QLabel(

            "Sistema de Dictámenes de No Utilidad"

        )

        subtitulo.setAlignment(Qt.AlignCenter)

        subtitulo.setStyleSheet("""

            font-size:18px;

            color:gray;

        """)

        descripcion = QLabel(

            "Bienvenido al Sistema de Dictámenes de No Utilidad.\n\n"
            "Seleccione una opción del menú lateral para comenzar."

        )

        descripcion.setAlignment(Qt.AlignCenter)

        descripcion.setStyleSheet("""

            font-size:15px;

        """)

        layout.addStretch()

        layout.addWidget(titulo)

        layout.addWidget(subtitulo)

        layout.addSpacing(30)

        layout.addWidget(descripcion)

        layout.addStretch()

        self.setLayout(layout)