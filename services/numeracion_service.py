"""
===============================================================================
SDNU

Servicio de Numeración

Descripción:
Obtiene el siguiente número de dictamen disponible
por año.
===============================================================================
"""

from data.database import Database


class NumeracionService:

    def __init__(self):

        self.db = Database()

    # ===============================================================
    # Obtener siguiente número
    # ===============================================================

    def siguiente_numero(self, anio):

        sql = """

        SELECT MAX(numero)

        FROM expedientes

        WHERE anio = ?

        """

        resultado = self.db.consultar(

            sql,

            (anio,)

        )

        if resultado[0][0] is None:

            return 1

        return resultado[0][0] + 1

    # ===============================================================
    # Verificar si existe
    # ===============================================================

    def existe(self, anio, numero):

        sql = """

        SELECT id

        FROM expedientes

        WHERE anio = ?

        AND numero = ?

        """

        resultado = self.db.consultar(

            sql,

            (anio, numero)

        )

        return len(resultado) > 0