"""
===============================================================================
Servicio Base de Datos
===============================================================================
"""

from data.database import Database


class DatabaseService:

    def __init__(self):

        self.db = Database()

    # ===============================================================

    def guardar_expediente(self, datos):

        sql = """

        INSERT INTO expedientes(

            anio,

            numero,

            fecha,

            ticket,

            origen,

            solicitante,

            cargo,

            unidad,

            ubicacion,

            tecnico,

            observaciones,

            estado

        )

        VALUES(?,?,?,?,?,?,?,?,?,?,?,?)

        """

        parametros = (

            datos["anio"],

            datos["numero"],

            datos["fecha"],

            datos["ticket"],

            datos["origen"],

            datos["solicitante"],

            datos["cargo"],

            datos["unidad"],

            datos["ubicacion"],

            datos["tecnico"],

            datos["observaciones"],

            "EN DIAGNOSTICO"

        )

        return self.db.ejecutar(

            sql,

            parametros

        )

    # ===============================================================

    def guardar_equipo(self, expediente_id, equipo):

        sql = """

        INSERT INTO equipos(

            expediente_id,

            tipo,

            inventario,

            serie,

            marca,

            modelo,

            diagnostico

        )

        VALUES(?,?,?,?,?,?,?)

        """

        parametros = (

            expediente_id,

            equipo["tipo"],

            equipo["inventario"],

            equipo["serie"],

            equipo["marca"],

            equipo["modelo"],

            equipo["diagnostico"]

        )

        self.db.ejecutar(

            sql,

            parametros

        )