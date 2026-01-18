"""
وحدة التشفير - تستخدم AES-256 لتشفير البيانات
"""
import os
import hashlib
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives import padding
import base64


class CryptoManager:
    """مدير التشفير وفك التشفير"""
    
    def __init__(self, master_password: str):
        """
        تهيئة مدير التشفير
        :param master_password: كلمة المرور الرئيسية
        """
        self.key = self._derive_key(master_password)
    
    def _derive_key(self, password: str) -> bytes:
        """
        توليد مفتاح تشفير من كلمة المرور
        """
        return hashlib.sha256(password.encode()).digest()
    
    def encrypt(self, plaintext: str) -> str:
        """
        تشفير النص
        :param plaintext: النص الأصلي
        :return: النص المشفر (base64)
        """
        # توليد IV عشوائي
        iv = os.urandom(16)
        
        # إنشاء cipher
        cipher = Cipher(
            algorithms.AES(self.key),
            modes.CBC(iv),
            backend=default_backend()
        )
        encryptor = cipher.encryptor()
        
        # إضافة padding
        padder = padding.PKCS7(128).padder()
        padded_data = padder.update(plaintext.encode()) + padder.finalize()
        
        # التشفير
        ciphertext = encryptor.update(padded_data) + encryptor.finalize()
        
        # دمج IV مع النص المشفر
        encrypted = iv + ciphertext
        
        return base64.b64encode(encrypted).decode()
    
    def decrypt(self, encrypted_text: str) -> str:
        """
        فك تشفير النص
        :param encrypted_text: النص المشفر (base64)
        :return: النص الأصلي
        """
        try:
            # فك base64
            encrypted = base64.b64decode(encrypted_text.encode())
            
            # استخراج IV
            iv = encrypted[:16]
            ciphertext = encrypted[16:]
            
            # إنشاء cipher
            cipher = Cipher(
                algorithms.AES(self.key),
                modes.CBC(iv),
                backend=default_backend()
            )
            decryptor = cipher.decryptor()
            
            # فك التشفير
            padded_data = decryptor.update(ciphertext) + decryptor.finalize()
            
            # إزالة padding
            unpadder = padding.PKCS7(128).unpadder()
            plaintext = unpadder.update(padded_data) + unpadder.finalize()
            
            return plaintext.decode()
        except Exception as e:
            raise ValueError("فشل فك التشفير - كلمة المرور الرئيسية خاطئة")
