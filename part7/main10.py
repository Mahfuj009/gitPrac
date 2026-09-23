#PyQt5 lineEdit
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow , QLineEdit, QPushButton


class Mainwindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(700,300,500,500)
        self.line_edit = QLineEdit(self)
        self.button = QPushButton("submit",self)

        self.iniUI()

    def iniUI(self):
        self.line_edit.setGeometry(10,10,200,40)
        self.line_edit.setStyleSheet("font-size:25px;"
                                     "font-family : Arial")

        self.button.setGeometry(210,10,100,40)
        self.button.setStyleSheet("font-size:25px;"
                                     "font-family : Arial")
        self.line_edit.setPlaceholderText("Enter your name ")
        self.button.clicked.connect(self.submit)

    def submit(self):
        text = self.line_edit.text()
        print(f"Hello {text}")
        print("You clicked the button")


def main():
    app = QApplication(sys.argv)
    window = Mainwindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
