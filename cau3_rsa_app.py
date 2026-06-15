import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from cau3_rsa_ui import Ui_MainWindow
from rsa_cipher import RSACipher

class RSAApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        
        self.cipher = RSACipher()
            
        self.ui.btn_gen_keys.clicked.connect(self.generate_keys)
        self.ui.btn_encrypt.clicked.connect(self.encrypt)
        self.ui.btn_decrypt.clicked.connect(self.decrypt)
        self.ui.btn_sign.clicked.connect(self.sign)
        self.ui.btn_verify.clicked.connect(self.verify)

    def generate_keys(self):
        self.cipher.generate_keys()
        QMessageBox.information(self, "Keys Generated", "RSA Keys have been generated successfully!")

    def encrypt(self):
        try:
            _, public_key = self.cipher.load_keys()
            message = self.ui.txt_plain_text.toPlainText()
            if not message:
                QMessageBox.warning(self, "Warning", "Please enter plain text!")
                return
            encrypted_bytes = self.cipher.encrypt(message, public_key)
            self.ui.txt_cipher_text.setPlainText(encrypted_bytes.hex())
            QMessageBox.information(self, "Success", "Encrypted Successfully")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Encryption failed: {e}")

    def decrypt(self):
        try:
            private_key, _ = self.cipher.load_keys()
            hex_cipher = self.ui.txt_cipher_text.toPlainText()
            if not hex_cipher:
                QMessageBox.warning(self, "Warning", "Please enter cipher text!")
                return
            encrypted_bytes = bytes.fromhex(hex_cipher)
            decrypted_message = self.cipher.decrypt(encrypted_bytes, private_key)
            if decrypted_message is False:
                QMessageBox.critical(self, "Error", "Decryption failed!")
            else:
                self.ui.txt_plain_text.setPlainText(decrypted_message)
                QMessageBox.information(self, "Success", "Decrypted Successfully")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Decryption failed: {e}")

    def sign(self):
        try:
            private_key, _ = self.cipher.load_keys()
            message = self.ui.txt_info.toPlainText()
            if not message:
                QMessageBox.warning(self, "Warning", "Please enter information to sign!")
                return
            signature_bytes = self.cipher.sign(message, private_key)
            self.ui.txt_sign.setPlainText(signature_bytes.hex())
            QMessageBox.information(self, "Success", "Signed Successfully")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Signing failed: {e}")

    def verify(self):
        try:
            _, public_key = self.cipher.load_keys()
            message = self.ui.txt_info.toPlainText()
            hex_signature = self.ui.txt_sign.toPlainText()
            if not message or not hex_signature:
                QMessageBox.warning(self, "Warning", "Please enter information and signature!")
                return
            signature_bytes = bytes.fromhex(hex_signature)
            is_valid = self.cipher.verify(message, signature_bytes, public_key)
            if is_valid:
                QMessageBox.information(self, "Success", "Verified Successfully")
            else:
                QMessageBox.warning(self, "Failed", "Verified Fail")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Verification failed: {e}")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RSAApp()
    window.show()
    sys.exit(app.exec_())
