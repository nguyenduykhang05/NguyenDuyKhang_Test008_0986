import rsa
import os

class RSACipher:
    def __init__(self):
        self.keys_dir = "rsa_keys"
        if not os.path.exists(self.keys_dir):
            os.makedirs(self.keys_dir)

    def generate_keys(self):
        public_key, private_key = rsa.newkeys(512)
        with open(f"{self.keys_dir}/publicKey.pem", "wb") as p:
            p.write(public_key.save_pkcs1())
        with open(f"{self.keys_dir}/privateKey.pem", "wb") as p:
            p.write(private_key.save_pkcs1())

    def load_keys(self):
        with open(f"{self.keys_dir}/privateKey.pem", "rb") as p:
            private_key = rsa.PrivateKey.load_pkcs1(p.read())
        with open(f"{self.keys_dir}/publicKey.pem", "rb") as p:
            public_key = rsa.PublicKey.load_pkcs1(p.read())
        return private_key, public_key

    def encrypt(self, message, key):
        return rsa.encrypt(message.encode('ascii'), key)

    def decrypt(self, ciphertext, key):
        try:
            return rsa.decrypt(ciphertext, key).decode('ascii')
        except Exception:
            return False

    def sign(self, message, private_key):
        return rsa.sign(message.encode('ascii'), private_key, 'SHA-256')

    def verify(self, message, signature, public_key):
        try:
            return rsa.verify(message.encode('ascii'), signature, public_key) == 'SHA-256'
        except rsa.VerificationError:
            return False
