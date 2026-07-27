"""
===============================================================================
SDNU
Sistema de Dictámenes de No Utilidad

Base de Datos
===============================================================================
"""

import sqlite3
from pathlib import Path


class Database:

    def __init__(self):

        carpeta = Path("C:/SDNU")

        carpeta.mkdir(exist_ok=True)

        self.ruta = carpeta / "sdnu.db"

        self.conexion = sqlite3.connect(self.ruta)

        self.cursor = self.conexion.cursor()

        self.crear_tablas()

    # =================================================================

    def crear_tablas(self):

        # -------------------------------------------------------------
        # EXPEDIENTES
        # -------------------------------------------------------------

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS expedientes(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            anio INTEGER,

            numero INTEGER,

            fecha TEXT,

            ticket TEXT,

            origen TEXT,

            solicitante TEXT,

            cargo TEXT,

            unidad TEXT,

            ubicacion TEXT,

            tecnico TEXT,

            observaciones TEXT,

            estado TEXT

        )

        """)

        # -------------------------------------------------------------
        # EQUIPOS
        # -------------------------------------------------------------

        self.cursor.execute("""

        CREATE TABLE IF NOT EXISTS equipos(

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            expediente_id INTEGER,

            tipo TEXT,

            inventario TEXT,

            serie TEXT,

            marca TEXT,

            modelo TEXT,

            diagnostico TEXT

        )

        """)

        self.conexion.commit()

    # =================================================================

    def ejecutar(self, sql, parametros=()):

        self.cursor.execute(sql, parametros)

        self.conexion.commit()

        return self.cursor.lastrowid

    # =================================================================

    def consultar(self, sql, parametros=()):

        self.cursor.execute(sql, parametros)

        return self.cursor.fetchall()

    # =================================================================

    def cerrar(self):

        self.conexion.close()