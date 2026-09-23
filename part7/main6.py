#Button

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel


class Mainwindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.button = QPushButton("Click here..", self)
        self.label = QLabel("Hello",self)
        self.iniUI()


    def iniUI(self):
        self.button.setGeometry(150,200,200,100)
        self.button.setStyleSheet("font-size : 30px;")
        self.button.clicked.connect(self.on_click)

        self.label.setGeometry(150,300,200,100)
        self.label.setStyleSheet("font-size : 30px")


    def on_click(self):
        print("Button clicked")
        self.button.setText("clicked")
        self.button.setDisabled(True)


def main():
    app = QApplication(sys.argv)
    window = Mainwindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
