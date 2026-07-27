"""
===============================================================================
SDNU
Sistema de Dictámenes de No Utilidad

Archivo:
main_window.py

Descripción:
Ventana principal del sistema.
Desde aquí se navega entre las diferentes páginas.
===============================================================================
"""

from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QListWidget,
    QHBoxLayout,
    QStackedWidget
)

from ui.pages.home_page import HomePage
from ui.pages.nuevo_expediente import NuevoExpedientePage


class MainWindow(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle(
            "SDNU - Sistema de Dictámenes de No Utilidad"
        )

        self.resize(1450, 850)

        self.crear_interfaz()

    # =================================================================

    def crear_interfaz(self):
        """
        Construye la ventana principal.
        """

        # --------------------------------------------------------------
        # Widget central
        # --------------------------------------------------------------

        central = QWidget()

        self.setCentralWidget(central)

        layout = QHBoxLayout()

        # --------------------------------------------------------------
        # Menú lateral
        # --------------------------------------------------------------

        self.menu = QListWidget()

        self.menu.setFixedWidth(220)

        self.menu.addItem("🏠 Inicio")

        self.menu.addItem("📄 Nuevo Expediente")

        self.menu.addItem("📂 Buscar")

        self.menu.addItem("⚙ Configuración")

        layout.addWidget(self.menu)

        # --------------------------------------------------------------
        # Área de páginas
        # --------------------------------------------------------------

        self.paginas = QStackedWidget()

        self.inicio = HomePage()

        self.nuevo = NuevoExpedientePage()

        self.paginas.addWidget(self.inicio)

        self.paginas.addWidget(self.nuevo)

        layout.addWidget(self.paginas)

        central.setLayout(layout)

        # --------------------------------------------------------------
        # Eventos
        # --------------------------------------------------------------

        self.menu.currentRowChanged.connect(
            self.cambiar_pagina
        )

        self.menu.setCurrentRow(0)

    # =================================================================

    def cambiar_pagina(self, indice):

        if indice < self.paginas.count():

            self.paginas.setCurrentIndex(indice)