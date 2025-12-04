import sys
import re
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, 
    QVBoxLayout, QGridLayout, QLineEdit, 
    QPushButton, QGraphicsDropShadowEffect
)
from PyQt6.QtCore import Qt


class Calculatrice(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Ma calculatrice - Mode standard")
        self.setFixedSize(300, 400)
        self.setStyleSheet("background-color : pink;")

        # Widget central
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        main_layout = QVBoxLayout()
        central_widget.setLayout(main_layout)

        # Écran d'affichage
        self.ecran = QLineEdit()
        self.ecran.setStyleSheet("""
            QLineEdit {
                background-color: #f5f5ff;
                border: 2px solid #6a0dad;
                border-radius: 8px;
                padding: 10px;
                font-size: 20px;
                color: #000000;
            }
        """)
        self.ecran.setReadOnly(True)
        self.ecran.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.ecran.setFixedHeight(60)
        main_layout.addWidget(self.ecran)

        # Boutons
        boutons = [
            ['AC', 'DE', '/', '*'],
            ['7', '8', '9', '-'],
            ['4', '5', '6', '+'],
            ['1', '2', '3', '='],
            ['0', '.', '%']
        ]

        grid_layout = QGridLayout()

        for ligne, ligne_boutons in enumerate(boutons):
            for colonne, symbole in enumerate(ligne_boutons):

                bouton = QPushButton(symbole)
                bouton.setFixedSize(60, 60)

                # Ombre
                ombre = QGraphicsDropShadowEffect()
                ombre.setBlurRadius(15)
                ombre.setXOffset(3)
                ombre.setYOffset(3)
                bouton.setGraphicsEffect(ombre)

                # Style
                if symbole == "AC":
                    bouton.setStyleSheet("""
                        QPushButton {
                            background-color: #ff006e;
                            color: white;
                            font-size: 18px;
                            border-radius: 10px;
                        }
                        QPushButton:hover { background-color: #ff4d94; }
                    """)
                elif symbole == "DE":
                    bouton.setStyleSheet("""
                        QPushButton {
                            background-color: #fb5607;
                            color: white;
                            font-size: 18px;
                            border-radius: 10px;
                        }
                        QPushButton:hover { background-color: #ff7b2e; }
                    """)
                elif symbole in ["=", "+", "-", "*", "/", "%"]:
                    bouton.setStyleSheet("""
                        QPushButton {
                            background-color: #6a0dad;
                            color: white;
                            font-size: 18px;
                            border-radius: 10px;
                        }
                        QPushButton:hover { background-color: #7f3fbf; }
                    """)
                else:
                    bouton.setStyleSheet("""
                        QPushButton {
                            background-color: #3a86ff;
                            color: white;
                            font-size: 18px;
                            border-radius: 10px;
                        }
                        QPushButton:hover { background-color: #5fa8ff; }
                    """)

                bouton.clicked.connect(self.clique_bouton)
                if symbole == "=":
                    bouton.setFixedSize(60, 130)   # plus grand que les autres
                    grid_layout.addWidget(bouton, ligne, colonne, 2, 1)
                else:
                    bouton.setFixedSize(60, 60)
                    grid_layout.addWidget(bouton, ligne, colonne)


        main_layout.addLayout(grid_layout)

        # Expression en cours
        self.expression = ""

    def clique_bouton(self):
        bouton = self.sender()
        value = bouton.text()

        if value == "AC":
            self.expression = ""
            self.ecran.clear()

        elif value == "DE":
            self.expression = self.expression[:-1]
            self.ecran.setText(self.expression)

        elif value == "%":
            try:
                nombres = re.findall(r'\d+\.?\d*', self.expression)
                if nombres:
                    dernier_nombre = nombres[-1]
                    pourcentage = str(float(dernier_nombre) / 100)

                    self.expression = self.expression[:-len(dernier_nombre)] + pourcentage
                    self.ecran.setText(self.expression)
            except:
                self.ecran.setText("Erreur")
                self.expression = ""

        elif value == "=":
            bouton.setStyleSheet("""
         QPushButton {
            background-color: #560bad;
                color: white;
                font-size: 22px;
                border-radius: 15px;
                font-weight: bold;
                            }
                QPushButton:hover { background-color: #7209b7; }
         """)
            try:
                resultat = str(eval(self.expression))
                self.ecran.setText(resultat)
                self.expression = resultat
            except:
                self.ecran.setText("Erreur")
                self.expression = ""

        else:
            self.expression += value
            self.ecran.setText(self.expression)


# Lancement de l'application
app = QApplication(sys.argv)
fenetre = Calculatrice()
fenetre.show()
sys.exit(app.exec())
