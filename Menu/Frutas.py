from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel, QPushButton, QRadioButton, QCheckBox, QGroupBox, QHBoxLayout, QVBoxLayout, QWidget, QMessageBox,QStackedLayout
import sys
from PyQt6.QtGui import QAction, QIcon

from pathlib import Path

def abs_path(nombre):
    return str(Path(__file__).parent.absolute() / nombre)

ruta=Path(__file__).resolve().parent.parent
sys.path.append(str(ruta))


class Ventana (QMainWindow):
    def __init__(self):
        super().__init__()

        
        menu = self.menuBar()
        menu_opciones  = menu.addMenu("Opciones")
        menu_opciones.addAction(
            QIcon(abs_path("snoopy2.webp")),
            "Ayuda",
            self.mostrar_info
        )
        menu_opciones.addAction(
            QIcon(abs_path("snoopy.jpg")),
            "Salir",
            "Ctrl+Q",
            self.close
        )

        layout_vertical_0 = QVBoxLayout()
        contenedor_principal = QWidget()
        contenedor_principal.setLayout(layout_vertical_0)


        layout_horizontal_1 =QHBoxLayout ()

        grupo_radio =QGroupBox("Elige la fruta que deseas cortar")
        layout_vertical_1 = QVBoxLayout()
        grupo_radio.setLayout(layout_vertical_1)
        radio_kiwi = QRadioButton("Kiwi")
        radio_kiwi.setIcon(QIcon(abs_path("kiwi.jpg")))
        radio_manzana = QRadioButton("Manzana")
        radio_manzana.setIcon(QIcon(abs_path("manzana.jpg")))
        radio_pera = QRadioButton("Pera")
        radio_pera.setIcon(QIcon(abs_path("pera.jpg")))

        layout_vertical_1.addWidget(radio_kiwi)
        layout_vertical_1.addWidget(radio_manzana)
        layout_vertical_1.addWidget(radio_pera)

        grupo_checkbox =QGroupBox("Elige la verdura que deseas cortar")
        layout_vertical_2 = QVBoxLayout()
        grupo_checkbox.setLayout(layout_vertical_2)
        checkbox_papa = QRadioButton("Papa")
        checkbox_papa.setIcon(QIcon(abs_path("papa.jpg")))
        checkbox_jitomate = QRadioButton("Jitomate")
        checkbox_jitomate.setIcon(QIcon(abs_path("jitomate1.jpg")))
        checkbox_cebolla = QRadioButton("Cebolla")
        checkbox_cebolla.setIcon(QIcon(abs_path("cebolla.webp")))


        layout_vertical_2.addWidget(checkbox_papa)
        layout_vertical_2.addWidget(checkbox_jitomate)
        layout_vertical_2.addWidget(checkbox_cebolla)

 
        layout_horizontal_1.addWidget(grupo_radio)
        layout_horizontal_1.addWidget(grupo_checkbox)

        layout_horizontal_2 =QHBoxLayout()

        boton1=QPushButton("Aceptar")
                           
        
        boton1.pressed.connect(self.boton_presionado)
        self.setCentralWidget(boton1)
        layout_horizontal_2.addWidget(boton1)

  
        layout_vertical_0.addLayout(layout_horizontal_1)
        layout_vertical_0.addLayout(layout_horizontal_2)



        self.setCentralWidget(contenedor_principal)
        self.resize(350, 300)

    def mostrar_info(self):
        QMessageBox.information(self, "Informacion", "Si necesita ayuda llame al cel: 55-14-14-47-53")
    
    def boton_presionado(self):
     print("Se esta cortando la fruta o verdura elegida")

def main():
    print("Dentro de main")
    app = QApplication (sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()