import sys
import math
import re
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QVBoxLayout, QGridLayout, QLineEdit,
    QPushButton, QGraphicsDropShadowEffect, QMessageBox, QHBoxLayout
)
from PyQt6.QtGui import QAction

from PyQt6.QtCore import Qt


# ================= Standard Calculator =================
class StandardCalculator(QWidget):
    def __init__(self):
        super().__init__()
        self.expression = ""
        self.layout = QVBoxLayout()
        self.setLayout(self.layout)

        # Écran
        self.display = QLineEdit()
        self.display.setReadOnly(True)
        self.display.setAlignment(Qt.AlignmentFlag.AlignRight)
        self.display.setFixedHeight(60)
        self.display.setStyleSheet("""
            QLineEdit {
                background-color: #f5f5ff;
                border: 2px solid #6a0dad;
                border-radius: 8px;
                padding: 10px;
                font-size: 20px;
                color: #000000;
            }
        """)
        self.layout.addWidget(self.display)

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

                # Style des boutons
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

                bouton.clicked.connect(self.click_button)
                if symbole == "=":
                    bouton.setFixedSize(60, 130)
                    grid_layout.addWidget(bouton, ligne, colonne, 2, 1)
                else:
                    grid_layout.addWidget(bouton, ligne, colonne)

        self.layout.addLayout(grid_layout)

    def click_button(self):
        bouton = self.sender()
        value = bouton.text()

        if value == "AC":
            self.expression = ""
            self.display.clear()
        elif value == "DE":
            self.expression = self.expression[:-1]
            self.display.setText(self.expression)
        elif value == "%":
            try:
                nombres = re.findall(r'\d+\.?\d*', self.expression)
                if nombres:
                    dernier_nombre = nombres[-1]
                    pourcentage = str(float(dernier_nombre)/100)
                    self.expression = self.expression[:-len(dernier_nombre)] + pourcentage
                    self.display.setText(self.expression)
            except:
                self.display.setText("Erreur")
                self.expression = ""
        elif value == "=":
            try:
                resultat = str(eval(self.expression))
                self.display.setText(resultat)
                self.expression = resultat
            except:
                self.display.setText("Erreur")
                self.expression = ""
        else:
            self.expression += value
            self.display.setText(self.expression)

# ================= Scientific Calculator =================
class ScientificCalculator(QWidget):
    def __init__(self, standard_display):
        super().__init__()
        self.standard_display = standard_display  # on lie avec l'écran standard
        self.layout = QGridLayout()
        self.setLayout(self.layout)

        self.buttons = [
            'π', 'cos', 'tan', 'sin',
            '2π', 'cosh', 'tanh', 'sinh',
            'log', 'log2', '√', 'e',
            'log10', 'deg', 'acosh', 'asinh',
            'log1p', 'expm1', 'x²', 'exp'
        ]
        self.create_buttons()

    def create_buttons(self):
        positions = [(i, j) for i in range(5) for j in range(4)]
        for pos, text in zip(positions, self.buttons):
            btn = QPushButton(text)
            btn.setFixedSize(70, 60)

            # STYLE
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #8338ec;
                    color: white;
                    font-size: 16px;
                    border-radius: 10px;
                }
                QPushButton:hover {
                    background-color: #9d4edd;
                }
            """)

            # OMBRE
            shadow = QGraphicsDropShadowEffect()
            shadow.setBlurRadius(15)
            shadow.setXOffset(3)
            shadow.setYOffset(3)
            btn.setGraphicsEffect(shadow)

            btn.clicked.connect(self.on_click)
            self.layout.addWidget(btn, *pos)


    def on_click(self):
        btn = self.sender()
        text = btn.text()
        try:
            value = float(self.standard_display.text())
        except:
            value = None

        if text == "π":
            self.standard_display.setText(self.standard_display.text() + str(math.pi))
        elif text == "2π":
            self.standard_display.setText(self.standard_display.text() + str(2*math.pi))
        elif text == "e":
            self.standard_display.setText(self.standard_display.text() + str(math.e))
        elif text == "√" and value is not None:
            self.standard_display.setText(str(math.sqrt(value)))
        elif text == "x²" and value is not None:
            self.standard_display.setText(str(value ** 2))
        elif text == "sin" and value is not None:
            self.standard_display.setText(str(math.sin(value)))
        elif text == "cos" and value is not None:
            self.standard_display.setText(str(math.cos(value)))
        elif text == "tan" and value is not None:
            self.standard_display.setText(str(math.tan(value)))
        elif text == "sinh" and value is not None:
            self.standard_display.setText(str(math.sinh(value)))
        elif text == "cosh" and value is not None:
            self.standard_display.setText(str(math.cosh(value)))
        elif text == "tanh" and value is not None:
            self.standard_display.setText(str(math.tanh(value)))
        elif text == "log" and value is not None:
            self.standard_display.setText(str(math.log(value)))
        elif text == "log2" and value is not None:
            self.standard_display.setText(str(math.log2(value)))
        elif text == "log10" and value is not None:
            self.standard_display.setText(str(math.log10(value)))
        elif text == "log1p" and value is not None:
            self.standard_display.setText(str(math.log1p(value)))
        elif text == "expm1" and value is not None:
            self.standard_display.setText(str(math.expm1(value)))
        elif text == "exp" and value is not None:
            self.standard_display.setText(str(math.exp(value)))
        elif text == "deg" and value is not None:
            self.standard_display.setText(str(math.degrees(value)))
        elif text == "acosh" and value is not None:
            self.standard_display.setText(str(math.acosh(value)))
        elif text == "asinh" and value is not None:
            self.standard_display.setText(str(math.asinh(value)))
        else:
            self.standard_display.setText(self.standard_display.text() + text)

# ================= Main Window =================
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Ma Super Calculatrice")
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)

        self.main_layout = QHBoxLayout()
        self.central_widget.setLayout(self.main_layout)

        # Standard
        self.standard_calc = StandardCalculator()
        self.main_layout.addWidget(self.standard_calc)

        # Scientific (initialement caché)
        self.scientific_calc = ScientificCalculator(self.standard_calc.display)
        self.scientific_calc.setVisible(False)
        self.main_layout.addWidget(self.scientific_calc)

        # Menu
        menu_bar = self.menuBar()

        # Fichier
        file_menu = menu_bar.addMenu("Fichier")
        scientific_action = QAction("Scientific", self)
        scientific_action.triggered.connect(self.show_scientific)
        file_menu.addAction(scientific_action)

        standard_action = QAction("Standard", self)
        standard_action.triggered.connect(self.show_standard)
        file_menu.addAction(standard_action)

        quit_action = QAction("Quitter", self)
        quit_action.triggered.connect(self.close)
        file_menu.addAction(quit_action)

        # Édition
        edit_menu = menu_bar.addMenu("Édition")
        copy_action = QAction("Copier", self)
        copy_action.triggered.connect(lambda: QApplication.clipboard().setText(self.standard_calc.display.text()))
        cut_action = QAction("Couper", self)
        cut_action.triggered.connect(lambda: self.cut_text())
        paste_action = QAction("Coller", self)
        paste_action.triggered.connect(lambda: self.paste_text())
        edit_menu.addAction(copy_action)
        edit_menu.addAction(cut_action)
        edit_menu.addAction(paste_action)

        # Aide
        help_menu = menu_bar.addMenu("Aide")
        about_action = QAction("À propos", self)
        about_action.triggered.connect(self.show_about)
        help_menu.addAction(about_action)

        self.adjustSize()

    def show_scientific(self):
        self.scientific_calc.setVisible(True)
        self.adjustSize()

    def show_standard(self):
        self.scientific_calc.setVisible(False)
        self.adjustSize()

    def cut_text(self):
        QApplication.clipboard().setText(self.standard_calc.display.text())
        self.standard_calc.display.clear()

    def paste_text(self):
        self.standard_calc.display.setText(QApplication.clipboard().text())

    def show_about(self):
        QMessageBox.information(self, "Aide", "Cette calculatrice a été créée par Flavie 😘.\nMode Standard et Scientifique disponibles.")


# ================= Application =================
app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())
