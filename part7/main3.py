#PyQt5 introduction

#pip install PyQt5

import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel   #label
from PyQt5.QtGui import QIcon
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt                                      #used for alingment



class Mainwindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("MY FIST WINDOW")
        self.setGeometry(700,300,500,500)
        self.setWindowIcon(QIcon("1st.jpg"))
        Label = QLabel("Hello",self)
        Label.setFont(QFont("Arial",40))
        Label.setGeometry(0,0,500,100)
        Label.setStyleSheet("color : Blue;"
                            "background-color : Yellow;"
                            "font-weight : bold;"
                            "font-style : italic;"
                            "text-decoration : underline;") #CSS like properties must end with semicolon

        #Label.setAlignment(Qt.AlignTop) #vertically top
        #Label.setAlignment(Qt.AlignBottom)
        #Label.setAlignment(Qt.AlignVCenter) #vertically center

        #Label.setAlignment(Qt.AlignRight) #horizontally right
        #Label.setAlignment(Qt.AlignHCenter) #horizontally center
        #Label.setAlignment(Qt.AlignLeft)

        #Label.setAlignment(Qt.AlignCenter | Qt.AlignTop)
        #Label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom)
        #Label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter)

        Label.setAlignment(Qt.AlignCenter)

def main():
    app = QApplication(sys.argv)
    window = Mainwindow()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
