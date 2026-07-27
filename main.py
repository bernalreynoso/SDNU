"""
===============================================================================
SDNU
Sistema de Dictámenes de No Utilidad

Archivo:
main.py

Autor:
Francisco Bernal Reynoso

Descripción:
Punto de entrada principal de la aplicación.
===============================================================================
"""

import sys

from PySide6.QtWidgets import QApplication

from data.database import Database
from ui.main_window import MainWindow


def main() -> None:
    """
    Inicializa el sistema.
    """

    # Crear la base de datos (si no existe)
    Database()

    # Crear aplicación Qt
    app = QApplication(sys.argv)

    # Crear ventana principal
    ventana = MainWindow()

    # Mostrar ventana
    ventana.show()

    # Ejecutar aplicación
    sys.exit(app.exec())


if __name__ == "__main__":
    main()