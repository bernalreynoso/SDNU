"""
===============================================================================
SDNU
Sistema de Dictámenes de No Utilidad

Pantalla:
Nuevo Expediente

Autor:
Francisco Bernal Reynoso

Descripción:
Pantalla principal para elaborar un Dictamen de No Utilidad.
===============================================================================
"""

from datetime import datetime

from PySide6.QtCore import Qt, QDate

from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QFormLayout,
    QGroupBox,
    QLabel,
    QLineEdit,
    QComboBox,
    QPushButton,
    QTextEdit,
    QMessageBox,
    QDateEdit,
    QTabWidget,
    QTableWidget,
    QTableWidgetItem,
    QHeaderView
)

from ui.dialogs.agregar_equipo import AgregarEquipoDialog

from services.database_service import DatabaseService
from services.equipo_service import EquipoService
from services.expediente_service import ExpedienteService


class NuevoExpedientePage(QWidget):

    def __init__(self):

        super().__init__()

        #=========================================================
        # Servicios
        #=========================================================

        self.db = DatabaseService()

        self.equipos = EquipoService()

        self.expediente = ExpedienteService()

        #=========================================================
        # Construir interfaz
        #=========================================================

        self.crear_interfaz()

        self.conectar_eventos()

    #=============================================================

    def conectar_eventos(self):

        self.btnAgregarEquipo.clicked.connect(
            self.agregar_equipo
        )

        self.btnEditarEquipo.clicked.connect(
            self.editar_equipo
        )

        self.btnEliminarEquipo.clicked.connect(
            self.eliminar_equipo
        )

        self.btnGuardar.clicked.connect(
            self.guardar_expediente
        )

    #=============================================================

    def crear_interfaz(self):

        layoutPrincipal = QVBoxLayout()

        self.tabs = QTabWidget()

        layoutPrincipal.addWidget(self.tabs)

        self.setLayout(layoutPrincipal)

        #=========================================================
        # DATOS GENERALES
        #=========================================================

        self.tabDatos = QWidget()

        self.tabs.addTab(
            self.tabDatos,
            "📄 Datos Generales"
        )

        layoutDatos = QVBoxLayout()

        self.tabDatos.setLayout(layoutDatos)

        grupo = QGroupBox("Información General")

        formulario = QFormLayout()

        self.txtNumero = QLineEdit()

        self.txtNumero.setPlaceholderText(
            "Número de Dictamen"
        )

        self.fecha = QDateEdit()

        self.fecha.setCalendarPopup(True)

        self.fecha.setDate(
            QDate.currentDate()
        )

        self.cmbOrigen = QComboBox()

        self.cmbOrigen.addItems([

            "Ticket",

            "Oficio",

            "Correo"

        ])

        self.txtTicket = QLineEdit()

        self.txtSolicitante = QLineEdit()

        self.txtCargo = QLineEdit()

        self.txtUnidad = QLineEdit()

        self.txtUbicacion = QLineEdit()

        self.cmbTecnico = QComboBox()

        self.cmbTecnico.addItem(
            "Francisco Bernal Reynoso"
        )

        self.txtObservaciones = QTextEdit()

        self.txtObservaciones.setMaximumHeight(90)

        formulario.addRow(
            "Número",
            self.txtNumero
        )

        formulario.addRow(
            "Fecha",
            self.fecha
        )

        formulario.addRow(
            "Origen",
            self.cmbOrigen
        )

        formulario.addRow(
            "Ticket",
            self.txtTicket
        )

        formulario.addRow(
            "Solicitante",
            self.txtSolicitante
        )

        formulario.addRow(
            "Cargo",
            self.txtCargo
        )

        formulario.addRow(
            "Unidad",
            self.txtUnidad
        )

        formulario.addRow(
            "Ubicación",
            self.txtUbicacion
        )

        formulario.addRow(
            "Técnico",
            self.cmbTecnico
        )

        formulario.addRow(
            "Observaciones",
            self.txtObservaciones
        )

        grupo.setLayout(formulario)

        layoutDatos.addWidget(grupo)

        # ==========================================================
        # PESTAÑA EQUIPOS
        # ==========================================================

        self.tabEquipos = QWidget()

        self.tabs.addTab(
            self.tabEquipos,
            "💻 Equipos"
        )

        layoutEquipos = QVBoxLayout()

        self.tabEquipos.setLayout(layoutEquipos)

        titulo = QLabel("Equipos incluidos en el Dictamen")

        titulo.setStyleSheet("""

            font-size:18px;

            font-weight:bold;

        """)

        layoutEquipos.addWidget(titulo)

        # ----------------------------------------------------------
        # TABLA
        # ----------------------------------------------------------

        self.tablaEquipos = QTableWidget()

        self.tablaEquipos.setColumnCount(7)

        self.tablaEquipos.setHorizontalHeaderLabels([

            "Tipo",

            "Inventario",

            "Serie",

            "Marca",

            "Modelo",

            "Fotos",

            "Estado"

        ])

        self.tablaEquipos.horizontalHeader().setSectionResizeMode(
            QHeaderView.Stretch
        )

        self.tablaEquipos.setSelectionBehavior(
            QTableWidget.SelectRows
        )

        self.tablaEquipos.setSelectionMode(
            QTableWidget.SingleSelection
        )

        layoutEquipos.addWidget(
            self.tablaEquipos
        )

        # ----------------------------------------------------------
        # BOTONES
        # ----------------------------------------------------------

        botonesEquipos = QHBoxLayout()

        self.btnAgregarEquipo = QPushButton(
            "Agregar"
        )

        self.btnEditarEquipo = QPushButton(
            "Editar"
        )

        self.btnEliminarEquipo = QPushButton(
            "Eliminar"
        )

        botonesEquipos.addWidget(
            self.btnAgregarEquipo
        )

        botonesEquipos.addWidget(
            self.btnEditarEquipo
        )

        botonesEquipos.addWidget(
            self.btnEliminarEquipo
        )

        botonesEquipos.addStretch()

        layoutEquipos.addLayout(
            botonesEquipos
        )

        # ==========================================================
        # DOCUMENTOS
        # ==========================================================

        self.tabDocumentos = QWidget()

        self.tabs.addTab(
            self.tabDocumentos,
            "📁 Documentos"
        )

        layoutDocs = QVBoxLayout()

        self.tabDocumentos.setLayout(
            layoutDocs
        )

        layoutDocs.addWidget(

            QLabel(

                "Aquí aparecerán los documentos generados."

            )

        )

        layoutDocs.addStretch()

        # ==========================================================
        # HISTORIAL
        # ==========================================================

        self.tabHistorial = QWidget()

        self.tabs.addTab(

            self.tabHistorial,

            "🕓 Historial"

        )

        layoutHistorial = QVBoxLayout()

        self.tabHistorial.setLayout(
            layoutHistorial
        )

        layoutHistorial.addWidget(

            QLabel(

                "Historial del expediente."

            )

        )

        layoutHistorial.addStretch()

        # ==========================================================
        # BOTONES GENERALES
        # ==========================================================

        botones = QHBoxLayout()

        self.btnGuardar = QPushButton(

            "Guardar Expediente"

        )

        self.btnGenerar = QPushButton(

            "Generar Dictamen"

        )

        botones.addStretch()

        botones.addWidget(
            self.btnGuardar
        )

        botones.addWidget(
            self.btnGenerar
        )

        layoutPrincipal.addLayout(
            botones
        )

    # ==============================================================
    # AGREGAR EQUIPO
    # ==============================================================

    def agregar_equipo(self):

        dialogo = AgregarEquipoDialog()

        if dialogo.exec():

            equipo = dialogo.obtener_datos()

            self.equipos.agregar(
                equipo
            )

            self.actualizar_tabla()

    # ==============================================================
    # ACTUALIZAR TABLA
    # ==============================================================

    def actualizar_tabla(self):

        self.tablaEquipos.setRowCount(0)

        equipos = self.equipos.obtener()

        for equipo in equipos:

            fila = self.tablaEquipos.rowCount()

            self.tablaEquipos.insertRow(fila)

            datos = [

                equipo["tipo"],

                equipo["inventario"],

                equipo["serie"],

                equipo["marca"],

                equipo["modelo"],

                str(len(equipo["fotografias"])),

                "Capturado"

            ]

            for columna, valor in enumerate(datos):
                self.tablaEquipos.setItem(

                    fila,

                    columna,

                    QTableWidgetItem(str(valor))

                )

        self.tablaEquipos.resizeRowsToContents()

    # ==============================================================
    # EDITAR EQUIPO
    # ==============================================================

    def editar_equipo(self):

        fila = self.tablaEquipos.currentRow()

        if fila < 0:
            QMessageBox.information(

                self,

                "SDNU",

                "Seleccione un equipo."

            )

            return

        equipo = self.equipos.obtener()[fila]

        dialogo = AgregarEquipoDialog(equipo)

        if dialogo.exec():
            self.equipos.editar(

                fila,

                dialogo.obtener_datos()

            )

            self.actualizar_tabla()

    # ==============================================================
    # ELIMINAR EQUIPO
    # ==============================================================

    def eliminar_equipo(self):

        fila = self.tablaEquipos.currentRow()

        if fila == -1:
            QMessageBox.warning(

                self,

                "SDNU",

                "Seleccione un equipo."

            )

            return

        respuesta = QMessageBox.question(

            self,

            "Eliminar",

            "¿Desea eliminar este equipo?",

            QMessageBox.Yes | QMessageBox.No

        )

        if respuesta == QMessageBox.Yes:

            self.equipos.eliminar(fila)

            self.actualizar_tabla()

    # ==============================================================
    # GUARDAR EXPEDIENTE
    # ==============================================================

    def guardar_expediente(self):

        if self.equipos.cantidad() == 0:

            QMessageBox.warning(

                self,

                "SDNU",

                "Debe agregar al menos un equipo."

            )

            return

        try:

            numero = int(self.txtNumero.text())

        except ValueError:

            numero = 0

        datos = {

            "anio": datetime.now().year,

            "numero": numero,

            "fecha": self.fecha.date().toString("dd/MM/yyyy"),

            "ticket": self.txtTicket.text().strip(),

            "origen": self.cmbOrigen.currentText(),

            "solicitante": self.txtSolicitante.text().strip(),

            "cargo": self.txtCargo.text().strip(),

            "unidad": self.txtUnidad.text().strip(),

            "ubicacion": self.txtUbicacion.text().strip(),

            "tecnico": self.cmbTecnico.currentText(),

            "observaciones": self.txtObservaciones.toPlainText().strip()

        }

        expediente_id = self.db.guardar_expediente(
            datos
        )

        for equipo in self.equipos.obtener():

            self.db.guardar_equipo(
                expediente_id,
                equipo
            )

        QMessageBox.information(

            self,

            "SDNU",

            "El expediente se guardó correctamente."

        )

        self.limpiar_formulario()

    # ==============================================================
    # LIMPIAR FORMULARIO
    # ==============================================================

    def limpiar_formulario(self):

        self.txtNumero.clear()

        self.fecha.setDate(QDate.currentDate())

        self.txtTicket.clear()

        self.txtSolicitante.clear()

        self.txtCargo.clear()

        self.txtUnidad.clear()

        self.txtUbicacion.clear()

        self.txtObservaciones.clear()

        self.equipos.limpiar()

        self.actualizar_tabla()

        self.tabs.setCurrentIndex(0)