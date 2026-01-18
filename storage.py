"""
وحدة التخزين - إدارة حفظ واسترجاع البيانات المشفرة
"""
import json
import os
from typing import Dict, List, Optional
from crypto_utils import CryptoManager


class PasswordStorage:
    """مدير تخزين كلمات المرور"""
    
    def __init__(self, storage_file: str = "passwords.enc"):
        """
        تهيئة مدير التخزين
        :param storage_file: مسار ملف التخزين
        """
        self.storage_file = storage_file
        self.crypto: Optional[CryptoManager] = None
        self.data: Dict = {}
    
    def initialize(self, master_password: str) -> bool:
        """
        تهيئة التخزين بكلمة المرور الرئيسية
        :param master_password: كلمة المرور الرئيسية
        :return: True إذا نجحت العملية
        """
        self.crypto = CryptoManager(master_password)
        
        if os.path.exists(self.storage_file):
            return self._load()
        else:
            self.data = {"passwords": []}
            return True
    
    def _load(self) -> bool:
        """تحميل البيانات من الملف"""
        try:
            with open(self.storage_file, 'r', encoding='utf-8') as f:
                encrypted_data = f.read()
            
            if not encrypted_data.strip():
                self.data = {"passwords": []}
                return True
            
            decrypted_json = self.crypto.decrypt(encrypted_data)
            self.data = json.loads(decrypted_json)
            return True
        except Exception as e:
            print(f"خطأ في تحميل البيانات: {e}")
            return False
    
    def _save(self) -> bool:
        """حفظ البيانات في الملف"""
        try:
            json_data = json.dumps(self.data, ensure_ascii=False, indent=2)
            encrypted_data = self.crypto.encrypt(json_data)
            
            with open(self.storage_file, 'w', encoding='utf-8') as f:
                f.write(encrypted_data)
            
            return True
        except Exception as e:
            print(f"خطأ في حفظ البيانات: {e}")
            return False

    def add_password(self, service: str, username: str, password: str, 
                     notes: str = "") -> bool:
        """
        إضافة كلمة مرور جديدة
        """
        entry = {
            "service": service,
            "username": username,
            "password": password,
            "notes": notes
        }
        
        self.data["passwords"].append(entry)
        return self._save()
    
    def get_all_passwords(self) -> List[Dict]:
        """الحصول على جميع كلمات المرور"""
        return self.data.get("passwords", [])
    
    def search_passwords(self, query: str) -> List[Dict]:
        """
        البحث عن كلمات مرور
        :param query: نص البحث
        :return: قائمة النتائج
        """
        query = query.lower()
        results = []
        
        for entry in self.data.get("passwords", []):
            if (query in entry["service"].lower() or 
                query in entry["username"].lower() or
                query in entry.get("notes", "").lower()):
                results.append(entry)
        
        return results
    
    def update_password(self, index: int, service: str = None, 
                       username: str = None, password: str = None,
                       notes: str = None) -> bool:
        """
        تحديث كلمة مرور موجودة
        """
        if index < 0 or index >= len(self.data["passwords"]):
            return False
        
        entry = self.data["passwords"][index]
        
        if service is not None:
            entry["service"] = service
        if username is not None:
            entry["username"] = username
        if password is not None:
            entry["password"] = password
        if notes is not None:
            entry["notes"] = notes
        
        return self._save()
    
    def delete_password(self, index: int) -> bool:
        """
        حذف كلمة مرور
        """
        if index < 0 or index >= len(self.data["passwords"]):
            return False
        
        self.data["passwords"].pop(index)
        return self._save()
    
    def get_password(self, index: int) -> Optional[Dict]:
        """
        الحصول على كلمة مرور محددة
        """
        if index < 0 or index >= len(self.data["passwords"]):
            return None
        
        return self.data["passwords"][index]
