from PyQt5 import QtCore, QtGui, QtWidgets
import os
os.environ['QT_QPA_PLATFORM_PLUGIN_PATH'] = "../platforms"

class Ui_RailFenceWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        MainWindow.resize(600, 400)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        
        self.label_title = QtWidgets.QLabel(self.centralwidget)
        self.label_title.setGeometry(QtCore.QRect(220, 10, 200, 30))
        font = QtGui.QFont()
        font.setPointSize(14)
        font.setBold(True)
        self.label_title.setFont(font)
        self.label_title.setObjectName("label_title")
        
        self.label_plain = QtWidgets.QLabel(self.centralwidget)
        self.label_plain.setGeometry(QtCore.QRect(30, 60, 80, 20))
        self.label_plain.setObjectName("label_plain")
        
        self.txt_plain_text = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_plain_text.setGeometry(QtCore.QRect(120, 60, 430, 100))
        self.txt_plain_text.setObjectName("txt_plain_text")
        
        self.label_rails = QtWidgets.QLabel(self.centralwidget)
        self.label_rails.setGeometry(QtCore.QRect(30, 180, 80, 20))
        self.label_rails.setObjectName("label_rails")
        
        self.spin_rails = QtWidgets.QSpinBox(self.centralwidget)
        self.spin_rails.setGeometry(QtCore.QRect(120, 180, 80, 25))
        self.spin_rails.setMinimum(2)
        self.spin_rails.setMaximum(100)
        self.spin_rails.setObjectName("spin_rails")
        
        self.label_cipher = QtWidgets.QLabel(self.centralwidget)
        self.label_cipher.setGeometry(QtCore.QRect(30, 220, 80, 20))
        self.label_cipher.setObjectName("label_cipher")
        
        self.txt_cipher_text = QtWidgets.QPlainTextEdit(self.centralwidget)
        self.txt_cipher_text.setGeometry(QtCore.QRect(120, 220, 430, 100))
        self.txt_cipher_text.setObjectName("txt_cipher_text")
        
        self.btn_encrypt = QtWidgets.QPushButton(self.centralwidget)
        self.btn_encrypt.setGeometry(QtCore.QRect(200, 340, 100, 30))
        self.btn_encrypt.setObjectName("btn_encrypt")
        
        self.btn_decrypt = QtWidgets.QPushButton(self.centralwidget)
        self.btn_decrypt.setGeometry(QtCore.QRect(320, 340, 100, 30))
        self.btn_decrypt.setObjectName("btn_decrypt")
        
        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Rail Fence Cipher"))
        self.label_title.setText(_translate("MainWindow", "RAIL FENCE CIPHER"))
        self.label_plain.setText(_translate("MainWindow", "Plain Text:"))
        self.label_rails.setText(_translate("MainWindow", "Num Rails:"))
        self.label_cipher.setText(_translate("MainWindow", "Cipher Text:"))
        self.btn_encrypt.setText(_translate("MainWindow", "Encrypt"))
        self.btn_decrypt.setText(_translate("MainWindow", "Decrypt"))
