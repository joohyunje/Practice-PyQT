import sys, subprocess
from PyQt5.QtWidgets import *

GUI_FILE_NAME = 'gui'
subprocess.run([
    sys.executable,          
    '-m', 'PyQt5.uic.pyuic', 
    '-x', f'{GUI_FILE_NAME}.ui', 
    '-o', f'{GUI_FILE_NAME}.py'
])
from gui import Ui_MainWindow


class Form(QMainWindow, Ui_MainWindow):

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.cnt = 0
        self.btnPush.clicked.connect(self.btnPush_Clicked)
        self.btnToggle.toggled.connect(self.btnToggle_Toggled)
        self.lblState.setStyleSheet('background-color: red')

    def btnPush_Clicked(self):
        t = {0:'red',1:'green',2:'blue'}
        self.lblColor.setStyleSheet(f'background-color: {t[self.cnt%3]}')
        self.cnt +=1


    def btnToggle_Toggled(self,state):
        b = {True : ("green","ON"),False:("red","OFF")}
        self.lblState.setStyleSheet(f'background-color: {b[state][0]}')
        self.btnToggle.setText(f'{b[state][1]}')



if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = Form()
    w.show()
    sys.exit(app.exec_())
