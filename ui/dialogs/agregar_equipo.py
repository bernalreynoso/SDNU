"""
===============================================================================
SDNU
Sistema de Dictámenes de No Utilidad

Archivo:
agregar_equipo.py

Descripción:
Permite agregar o editar un equipo dentro del expediente.
===============================================================================
"""
from data.plantillas_diagnostico import PLANTILLAS

from pathlib import Path

from PySide6.QtCore import Qt

from PySide6.QtGui import QPixmap

from PySide6.QtWidgets import (

    QDialog,

    QLabel,

    QPushButton,

    QVBoxLayout,

    QHBoxLayout,

    QFormLayout,

    QComboBox,

    QLineEdit,

    QTextEdit,

    QFileDialog,

    QFrame,

    QGridLayout,

    QMessageBox,

    QCheckBox

)


class AgregarEquipoDialog(QDialog):

    def __init__(self, equipo=None):

        super().__init__()

        self.setWindowTitle("Equipo")

        self.resize(950,720)

        self.fotografias=[]

        self.equipo_original=equipo

        self.crear_interfaz()

        self.conectar_eventos()

        self.cmbPlantilla.currentTextChanged.connect(

            self.cargar_plantilla
        )

        self.cargar_plantilla()

        if equipo is not None:
            self.cargar_equipo()


    #=============================================================

    def crear_interfaz(self):

        layoutPrincipal=QVBoxLayout()

        #=========================================================
        # DATOS DEL EQUIPO
        #=========================================================

        grupo=QFrame()

        formulario=QFormLayout()

        self.cmbTipo=QComboBox()

        self.cmbTipo.addItems([

            "CPU",

            "Laptop",

            "Monitor",

            "Impresora",

            "Escáner",

            "No Break",

            "Servidor",

            "Proyector",

            "Switch",

            "Otro"

        ])

        self.cmbMarca=QComboBox()

        self.cmbMarca.addItems([

            "HP",

            "Dell",

            "Lenovo",

            "Lanix",

            "Acer",

            "Asus",

            "Brother",

            "Canon",

            "Epson",

            "Xerox",

            "APC",

            "Otro"

        ])

        self.txtModelo=QLineEdit()

        self.txtInventario=QLineEdit()

        self.chkInventario=QCheckBox(

            "Sin número de inventario"

        )

        self.txtSerie=QLineEdit()

        self.chkSerie=QCheckBox(

            "Sin número de serie"

        )

        # =========================================================
        # DIAGNÓSTICO BASE
        # =========================================================

        self.cmbPlantilla = QComboBox()

        self.cmbPlantilla.addItems(

            PLANTILLAS.keys()

        )

        self.txtDiagnostico = QTextEdit()

        self.txtDiagnostico.setMaximumHeight(170)

        formulario.addRow(

            "Tipo",

            self.cmbTipo

        )

        formulario.addRow(

            "Marca",

            self.cmbMarca

        )

        formulario.addRow(

            "Modelo",

            self.txtModelo

        )

        formulario.addRow(

            "Inventario",

            self.txtInventario

        )

        formulario.addRow(

            "",

            self.chkInventario

        )

        formulario.addRow(

            "Serie",

            self.txtSerie

        )

        formulario.addRow(

            "",

            self.chkSerie

        )

        formulario.addRow(

            "Diagnóstico Base",

            self.cmbPlantilla

        )

        formulario.addRow(

            "Diagnóstico",

            self.txtDiagnostico

        )

        grupo.setLayout(formulario)

        layoutPrincipal.addWidget(grupo)

        #=========================================================
        # ÁREA DE FOTOGRAFÍAS
        #=========================================================

        titulo=QLabel(

            "Fotografías"

        )

        titulo.setStyleSheet("""

            font-size:18px;

            font-weight:bold;

        """)

        layoutPrincipal.addWidget(titulo)

        self.areaFotos=QFrame()

        self.areaFotos.setMinimumHeight(180)

        self.areaFotos.setFrameShape(

            QFrame.Box

        )

        self.areaFotos.setStyleSheet("""

            QFrame{

                border:2px dashed gray;

                border-radius:8px;

            }

        """)

        areaLayout=QVBoxLayout()

        self.areaFotos.setLayout(

            areaLayout

        )

        texto=QLabel(

            "Arrastre fotografías aquí\n\n"

            "o\n\n"

            "Seleccione una carpeta"

        )

        texto.setAlignment(

            Qt.AlignCenter

        )

        areaLayout.addStretch()

        areaLayout.addWidget(texto)

        areaLayout.addStretch()

        layoutPrincipal.addWidget(

            self.areaFotos

        )

        #=========================================================
        # BOTONES DE FOTOGRAFÍAS
        #=========================================================

        botonesFotos = QHBoxLayout()

        self.btnSeleccionarFotos = QPushButton(
            "Seleccionar Fotografías"
        )

        self.btnSeleccionarCarpeta = QPushButton(
            "Seleccionar Carpeta"
        )

        botonesFotos.addWidget(
            self.btnSeleccionarFotos
        )

        botonesFotos.addWidget(
            self.btnSeleccionarCarpeta
        )

        botonesFotos.addStretch()

        layoutPrincipal.addLayout(
            botonesFotos
        )

        #=========================================================
        # MINIATURAS
        #=========================================================

        self.gridMiniaturas = QGridLayout()

        layoutPrincipal.addLayout(
            self.gridMiniaturas
        )

        #=========================================================
        # BOTONES FINALES
        #=========================================================

        botones = QHBoxLayout()

        self.btnGuardar = QPushButton(
            "Guardar"
        )

        self.btnCancelar = QPushButton(
            "Cancelar"
        )

        botones.addStretch()

        botones.addWidget(
            self.btnGuardar
        )

        botones.addWidget(
            self.btnCancelar
        )

        layoutPrincipal.addLayout(
            botones
        )

        self.setLayout(layoutPrincipal)

    #=============================================================

    def conectar_eventos(self):



        self.btnCancelar.clicked.connect(
            self.reject
        )

        self.btnGuardar.clicked.connect(
            self.validar
        )

        self.btnSeleccionarFotos.clicked.connect(
            self.seleccionar_fotos
        )

        self.btnSeleccionarCarpeta.clicked.connect(
            self.seleccionar_carpeta
        )

        self.chkInventario.toggled.connect(
            self.inventario_sn
        )

        self.chkSerie.toggled.connect(
            self.serie_sn
        )

    # =============================================================
    # CARGAR PLANTILLA
    # =============================================================

    def cargar_plantilla(self):

        nombre = self.cmbPlantilla.currentText()

        texto = PLANTILLAS.get(
            nombre,
            ""
        )

        self.txtDiagnostico.setPlainText(
            texto.strip()
        )

    #=============================================================
    # FOTOGRAFÍAS
    #=============================================================

    def seleccionar_fotos(self):

        archivos, _ = QFileDialog.getOpenFileNames(

            self,

            "Seleccionar Fotografías",

            "",

            "Imágenes (*.jpg *.jpeg *.png *.bmp)"

        )

        if archivos:

            self.fotografias = archivos

            self.actualizar_miniaturas()

    #=============================================================

    def seleccionar_carpeta(self):

        carpeta = QFileDialog.getExistingDirectory(

            self,

            "Seleccionar Carpeta"

        )

        if not carpeta:

            return

        self.fotografias = []

        extensiones = (
            ".jpg",
            ".jpeg",
            ".png",
            ".bmp"
        )

        for archivo in Path(carpeta).iterdir():

            if archivo.suffix.lower() in extensiones:

                self.fotografias.append(
                    str(archivo)
                )

        self.actualizar_miniaturas()

    #=============================================================

    def actualizar_miniaturas(self):

        while self.gridMiniaturas.count():

            item = self.gridMiniaturas.takeAt(0)

            if item.widget():

                item.widget().deleteLater()

        fila = 0

        columna = 0

        for ruta in self.fotografias:

            lbl = QLabel()

            lbl.setFixedSize(110,110)

            lbl.setScaledContents(True)

            lbl.setPixmap(
                QPixmap(ruta)
            )

            self.gridMiniaturas.addWidget(
                lbl,
                fila,
                columna
            )

            columna += 1

            if columna == 4:

                columna = 0

                fila += 1

    # =============================================================
    # INVENTARIO S/N
    # =============================================================

    def inventario_sn(self):

        if self.chkInventario.isChecked():

            self.txtInventario.setText("S/N")

            self.txtInventario.setEnabled(False)

        else:

            self.txtInventario.clear()

            self.txtInventario.setEnabled(True)

    # =============================================================
    # SERIE S/N
    # =============================================================

    def serie_sn(self):

        if self.chkSerie.isChecked():

            self.txtSerie.setText("S/N")

            self.txtSerie.setEnabled(False)

        else:

            self.txtSerie.clear()

            self.txtSerie.setEnabled(True)

    # =============================================================
    # CARGAR EQUIPO PARA EDICIÓN
    # =============================================================

    def cargar_equipo(self):

        equipo = self.equipo_original

        self.cmbTipo.setCurrentText(
            equipo["tipo"]
        )

        self.cmbMarca.setCurrentText(
            equipo["marca"]
        )

        self.txtModelo.setText(
            equipo["modelo"]
        )

        self.txtInventario.setText(
            equipo["inventario"]
        )

        self.txtSerie.setText(
            equipo["serie"]
        )

        self.txtDiagnostico.setPlainText(
            equipo["diagnostico"]
        )

        self.fotografias = equipo.get(
            "fotografias",
            []
        )

        if self.txtInventario.text() == "S/N":

            self.chkInventario.setChecked(True)

        if self.txtSerie.text() == "S/N":

            self.chkSerie.setChecked(True)

        self.actualizar_miniaturas()

    # =============================================================
    # VALIDAR
    # =============================================================

    def validar(self):

        if self.txtModelo.text().strip() == "":

            QMessageBox.warning(

                self,

                "SDNU",

                "Debe capturar el modelo."

            )

            return

        if self.txtDiagnostico.toPlainText().strip() == "":

            QMessageBox.warning(

                self,

                "SDNU",

                "Debe capturar el diagnóstico."

            )

            return

        self.accept()

    # =============================================================
    # DEVOLVER DATOS
    # =============================================================

    def obtener_datos(self):

        return {

            "tipo": self.cmbTipo.currentText(),

            "marca": self.cmbMarca.currentText(),

            "modelo": self.txtModelo.text().strip(),

            "inventario": self.txtInventario.text().strip(),

            "serie": self.txtSerie.text().strip(),

            "diagnostico": self.txtDiagnostico.toPlainText().strip(),

            "fotografias": self.fotografias

        }