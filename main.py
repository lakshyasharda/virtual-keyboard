from PyQt5.QtWidgets import QApplication,QMainWindow,QLabel,QPushButton,QLineEdit,QVBoxLayout,QGridLayout,QWidget
from PyQt5.QtGui import QIcon
import sys
from PyQt5.QtCore import Qt
import os

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Virtual Keyboard")
        icon_path = os.path.join(
        os.path.dirname(__file__),
        "assets",
        "Keyboard logo.jpg"
        )
        self.setWindowIcon(QIcon(icon_path))

        self.display =QLineEdit(self)
        self.display.setReadOnly(True)
        self.display.setGeometry(40,20,420,50)
        self.display.setStyleSheet("background-color:rgb(184, 224, 223);"
                                  "font-style:Aries;"
                                  "font-size:20px"
                                  )
        
        self.setGeometry(500,100,500,270)
        
        central_widget=QWidget(self)
        self.setCentralWidget(central_widget)


        bn1=QPushButton("1",self)
        bn2=QPushButton("2",self)
        bn3=QPushButton("3",self)
        bn4=QPushButton("4",self)
        bn5=QPushButton("5",self)
        bn6=QPushButton("6",self)
        bn7=QPushButton("7",self)
        bn8=QPushButton("8",self)
        bn9=QPushButton("9",self)
        bn0=QPushButton("0",self)


        b1=QPushButton("Q",self)
        b2=QPushButton("W",self)
        b3=QPushButton("E",self)
        b4=QPushButton("R",self)
        b5=QPushButton("T",self)
        b6=QPushButton("Y",self)
        b7=QPushButton("U",self)
        b8=QPushButton("I",self)
        b9=QPushButton("O",self)
        b10=QPushButton("P",self)

        b11=QPushButton("A",self)
        b12=QPushButton("S",self)
        b13=QPushButton("D",self)
        b14=QPushButton("F",self)
        b15=QPushButton("G",self)
        b16=QPushButton("H",self)
        b17=QPushButton("J",self)
        b18=QPushButton("K",self)
        b19=QPushButton("L",self)
        delete=QPushButton("del",self)

        b20=QPushButton("Z",self)
        b21=QPushButton("X",self)
        b22=QPushButton("C",self)
        b23=QPushButton("V",self)
        b24=QPushButton("B",self)
        b25=QPushButton("N",self)
        b26=QPushButton("M",self)
        self.caps=QPushButton("CAP",self)

        self.cap_state=False
        self.caps.setCheckable(True)
        self.caps.setObjectName("caps")


        brac1=QPushButton("(",self)
        brac2=QPushButton(")",self)

        space =QPushButton("Space",self)
        dot=QPushButton(".",self)
        Qmark=QPushButton("?",self)
        quotes=QPushButton("'",self)
        comma=QPushButton(",",self)
        clear=QPushButton("AC",self)

        self.setStyleSheet("""
                    QPushButton {
                        background-color: #abb8b4;
                        border: none;
                           border-radius:6px;
                    }

                    QPushButton:hover {
                        background-color: #5f6966;
                    }

                    QPushButton:pressed {
                        background-color: #1abc9c;
                    }
                    #caps {
                        background-color: #abb8b4;
                        border: none;
                        border-radius: 6px;
                    }

                    #caps:hover {
                        background-color: #5f6966;
                    }

                    #caps:checked {
                        background-color: #323836;
                    }

                    #caps:checked:hover {
                        background-color: #5f6966;
                    }

                    #caps:pressed {
                        background-color: #1abc9c;
                    }
                    """)

        grid=QGridLayout()
        vbox=QVBoxLayout()

        grid.addWidget(bn1,0,0)
        grid.addWidget(bn2,0,1)
        grid.addWidget(bn3,0,2)
        grid.addWidget(bn4,0,3)
        grid.addWidget(bn5,0,4)
        grid.addWidget(bn6,0,5)
        grid.addWidget(bn7,0,6)
        grid.addWidget(bn8,0,7)
        grid.addWidget(bn9,0,8)
        grid.addWidget(bn0,0,9)

        grid.addWidget(b1,1,0)
        grid.addWidget(b2,1,1)
        grid.addWidget(b3,1,2)
        grid.addWidget(b4,1,3)
        grid.addWidget(b5,1,4)
        grid.addWidget(b6,1,5)
        grid.addWidget(b7,1,6)
        grid.addWidget(b8,1,7)
        grid.addWidget(b9,1,8)
        grid.addWidget(b10,1,9)

        grid.addWidget(b11,2,0)
        grid.addWidget(b12,2,1)
        grid.addWidget(b13,2,2)
        grid.addWidget(b14,2,3)
        grid.addWidget(b15,2,4)
        grid.addWidget(b16,2,5)
        grid.addWidget(b17,2,6)
        grid.addWidget(b18,2,7)
        grid.addWidget(b19,2,8)
        grid.addWidget(delete,2,9)

        grid.addWidget(b20,3,1)
        grid.addWidget(b21,3,2)
        grid.addWidget(b22,3,3)
        grid.addWidget(b23,3,4)
        grid.addWidget(b24,3,5)
        grid.addWidget(b25,3,6)
        grid.addWidget(b26,3,7)
        grid.addWidget(self.caps,3,0)
        grid.addWidget(brac1,3,8)
        grid.addWidget(brac2,3,9)

        grid.addWidget(   space, 4, 2, 1, 5)  
        grid.addWidget(comma,4,0)
        grid.addWidget(dot,4,1)
        grid.addWidget(Qmark,4,7)
        grid.addWidget(quotes,4,8)
        grid.addWidget(clear,4,9)


        vbox.addLayout(grid)
        central_widget.setLayout(vbox)

        bn1.clicked.connect(lambda: self.on_click(bn1.text()))
        bn2.clicked.connect(lambda: self.on_click(bn2.text()))
        bn3.clicked.connect(lambda: self.on_click(bn3.text()))
        bn4.clicked.connect(lambda: self.on_click(bn4.text()))
        bn5.clicked.connect(lambda: self.on_click(bn5.text()))
        bn6.clicked.connect(lambda: self.on_click(bn6.text()))
        bn7.clicked.connect(lambda: self.on_click(bn7.text()))
        bn8.clicked.connect(lambda: self.on_click(bn8.text()))
        bn9.clicked.connect(lambda: self.on_click(bn9.text()))
        bn0.clicked.connect(lambda: self.on_click(bn0.text()))

        b1.clicked.connect(lambda: self.on_click(b1.text()))
        b2.clicked.connect(lambda: self.on_click(b2.text()))
        b3.clicked.connect(lambda: self.on_click(b3.text()))
        b4.clicked.connect(lambda: self.on_click(b4.text()))
        b5.clicked.connect(lambda: self.on_click(b5.text()))
        b6.clicked.connect(lambda: self.on_click(b6.text()))
        b7.clicked.connect(lambda: self.on_click(b7.text()))
        b8.clicked.connect(lambda: self.on_click(b8.text()))
        b9.clicked.connect(lambda: self.on_click(b9.text()))
        b10.clicked.connect(lambda: self.on_click(b10.text()))

        b11.clicked.connect(lambda: self.on_click(b11.text()))
        b12.clicked.connect(lambda: self.on_click(b12.text()))
        b13.clicked.connect(lambda: self.on_click(b13.text()))
        b14.clicked.connect(lambda: self.on_click(b14.text()))
        b15.clicked.connect(lambda: self.on_click(b15.text()))
        b16.clicked.connect(lambda: self.on_click(b16.text()))
        b17.clicked.connect(lambda: self.on_click(b17.text()))
        b18.clicked.connect(lambda: self.on_click(b18.text()))
        b19.clicked.connect(lambda: self.on_click(b19.text()))

        b20.clicked.connect(lambda: self.on_click(b20.text()))
        b21.clicked.connect(lambda: self.on_click(b21.text()))
        b22.clicked.connect(lambda: self.on_click(b22.text()))
        b23.clicked.connect(lambda: self.on_click(b23.text()))
        b24.clicked.connect(lambda: self.on_click(b24.text()))
        b25.clicked.connect(lambda: self.on_click(b25.text()))
        b26.clicked.connect(lambda: self.on_click(b26.text()))

        brac1.clicked.connect(lambda: self.on_click(brac1.text()))
        brac2.clicked.connect(lambda: self.on_click(brac2.text()))
        dot.clicked.connect(lambda: self.on_click(dot.text()))
        Qmark.clicked.connect(lambda: self.on_click(Qmark.text()))
        quotes.clicked.connect(lambda: self.on_click(quotes.text()))
        comma.clicked.connect(lambda: self.on_click(comma.text()))

        delete.clicked.connect(lambda: self.del_click())

        space.clicked.connect(lambda:self.space_click())

        clear.clicked.connect(lambda:self.AC_click())

        self.caps.clicked.connect(lambda:self.caps_click())

            

    def on_click(self,char):
        current =self.display.text()
        if char.isalpha(): 
            if not self.cap_state:
                self.display.setText(current + char.lower())
            else:
                self.display.setText(current + char.upper())
        else:
            self.display.setText(current + char)


    def AC_click(self):
        self.display.setText("")
    
    def space_click(self,txt=' '):
        current =self.display.text()
        self.display.setText(current + txt)

    def caps_click(self):
        self.cap_state = not (self.cap_state)
        self.caps.setChecked(self.cap_state)

    def del_click(self):
        current=self.display.text()
        self.display.setText(current[:-1])

        
def main():
    app  = QApplication(sys.argv)
    window =MainWindow()
    window.show()
    sys.exit(app.exec_())

if __name__ =="__main__":
    main()

    