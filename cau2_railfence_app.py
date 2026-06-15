import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from cau2_railfence_ui import Ui_RailFenceWindow
from railfence_cipher import RailFenceCipher

class RailFenceApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_RailFenceWindow()
        self.ui.setupUi(self)
        self.cipher = RailFenceCipher()
        
        self.ui.btn_encrypt.clicked.connect(self.encrypt)
        self.ui.btn_decrypt.clicked.connect(self.decrypt)

    def encrypt(self):
        plain_text = self.ui.txt_plain_text.toPlainText()
        num_rails = self.ui.spin_rails.value()
        
        if not plain_text:
            QMessageBox.warning(self, "Warning", "Please enter plain text!")
            return
            
        cipher_text = self.cipher.rail_fence_encrypt(plain_text, num_rails)
        self.ui.txt_cipher_text.setPlainText(cipher_text)
        QMessageBox.information(self, "Success", "Encrypted Successfully")

    def decrypt(self):
        cipher_text = self.ui.txt_cipher_text.toPlainText()
        num_rails = self.ui.spin_rails.value()
        
        if not cipher_text:
            QMessageBox.warning(self, "Warning", "Please enter cipher text!")
            return
            
        plain_text = self.cipher.rail_fence_decrypt(cipher_text, num_rails)
        self.ui.txt_plain_text.setPlainText(plain_text)
        QMessageBox.information(self, "Success", "Decrypted Successfully")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RailFenceApp()
    window.show()
    sys.exit(app.exec_())
