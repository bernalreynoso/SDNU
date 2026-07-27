"""
===============================================================================
SDNU
Sistema de Dictámenes de No Utilidad

Archivo:
word_service.py

Descripción:
Servicio encargado de generar los dictámenes en Word.

Autor:
Francisco Bernal Reynoso
===============================================================================
"""

from pathlib import Path
import shutil


class WordService:

    def __init__(self):

        # Carpeta donde se encuentran las plantillas
        self.templates = Path("templates")

        # Carpeta donde se generarán los documentos
        self.output = Path("output")

    # =======================================================================
    # Crear carpeta del expediente
    # =======================================================================

    def crear_carpeta_expediente(self, folio):

        carpeta = self.output / folio

        carpeta.mkdir(
            parents=True,
            exist_ok=True
        )

        return carpeta

    # ==============================================|||=========================
    # Copiar plantilla
    # =======================================================================

    def crear_documento(self, folio):

        carpeta = self.crear_carpeta_expediente(folio)

        origen = self.templates / "dictamen_template.docx"

        destino = carpeta / "Dictamen.docx"

        shutil.copy2(origen, destino)

        return destino