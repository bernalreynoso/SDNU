"""
===============================================================================
SDNU

Archivo:
expediente_service.py

Descripción:
Administra la información del expediente.
===============================================================================
"""


class ExpedienteService:

    def __init__(self):

        self.limpiar()

    # =================================================================

    def limpiar(self):

        self.datos = {

            "anio": None,

            "numero": None,

            "fecha": "",

            "ticket": "",

            "origen": "",

            "solicitante": "",

            "cargo": "",

            "unidad": "",

            "ubicacion": "",

            "tecnico": "",

            "observaciones": ""

        }

    # =================================================================

    def guardar(self, datos):

        self.datos = datos

    # =================================================================

    def obtener(self):

        return self.datos