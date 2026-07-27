"""
===============================================================================
SDNU
Sistema de Dictámenes de No Utilidad

Archivo:
equipo_service.py

Descripción:
Servicio encargado de administrar la lista de equipos del expediente.
===============================================================================
"""


class EquipoService:

    def __init__(self):
        """
        Lista temporal de equipos del expediente.
        """
        self.equipos = []

    # =================================================================

    def agregar(self, equipo):
        """
        Agrega un equipo.
        """

        self.equipos.append(equipo)

    # =================================================================

    def editar(self, indice, equipo):
        """
        Edita un equipo existente.
        """

        self.equipos[indice] = equipo

    # =================================================================

    def eliminar(self, indice):
        """
        Elimina un equipo.
        """

        del self.equipos[indice]

    # =================================================================

    def obtener(self):
        """
        Regresa todos los equipos.
        """

        return self.equipos

    # =================================================================

    def cantidad(self):
        """
        Regresa la cantidad de equipos.
        """

        return len(self.equipos)

    # =================================================================

    def limpiar(self):
        """
        Limpia la lista.
        """

        self.equipos.clear()