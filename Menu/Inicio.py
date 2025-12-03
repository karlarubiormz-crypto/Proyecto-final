from PyQt6.QtWidgets import QApplication, QMainWindow, QSplashScreen, QLabel, QVBoxLayout, QProgressBar

from PyQt6.QtGui import QPixmap, QFont, QColor

from PyQt6.QtCore import Qt, QTimer 
from Frutas import Ventana
import sys
from pathlib import Path

def abs_path(nombre):
    return str(Path(__file__).parent.absolute() / nombre)

class SplashScreen(QSplashScreen):
    def __init__(self):
        super().__init__()
        imagen = QPixmap(abs_path("snoopy.webp"))
        self.setPixmap(imagen)

        self.titulo = QLabel(self)
        self.titulo.setText("Bienvenido a nuestra cortadora")
        self.titulo.setFont(QFont("Times New Roman", 48))
        self.titulo.setStyleSheet("color: black")
        self.titulo.setAlignment(Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignHCenter)

        self.progreso = QProgressBar(self)
        self.progreso.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.progreso.setMaximum(100)
        self.progreso.setMinimum(0)
        self.progreso.setStyleSheet("QProgressBar {color:red;}")

        self.layout = QVBoxLayout(self)
        self.layout.addWidget(self.titulo)
        self.layout.addWidget(self.progreso)
        self.layout.setContentsMargins(30, 10, 30, 50)
        self.showMessage("Cargando menu...", Qt.AlignmentFlag.AlignBottom | Qt.AlignmentFlag.AlignHCenter , color=QColor("#EFE4E4"))

    def actualizar_progreso(self, valor):
        self.progreso.setValue(valor)

class Inicio(Ventana):
    def __init__(self):
        super().__init__()
   


def main():
    print("Dentro de main")
    app = QApplication (sys.argv)

    splash = SplashScreen()
    splash.show()

    ventana =  Inicio()

    def load_application():
        for i in range (101):
            QTimer.singleShot(i*40, lambda value=i: splash.actualizar_progreso(value))
        QTimer.singleShot(4000, splash.close)
        QTimer.singleShot(4000, ventana.show)


    load_application()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()