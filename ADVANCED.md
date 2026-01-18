# 🚀 الاستخدام المتقدم - Advanced Usage

## 📚 جدول المحتويات
1. [الاستخدام البرمجي](#الاستخدام-البرمجي)
2. [التكامل مع سكريبتات أخرى](#التكامل-مع-سكريبتات-أخرى)
3. [النسخ الاحتياطي التلقائي](#النسخ-الاحتياطي-التلقائي)
4. [تصدير واستيراد البيانات](#تصدير-واستيراد-البيانات)
5. [أتمتة المهام](#أتمتة-المهام)

---

## الاستخدام البرمجي

### استخدام المكتبات مباشرة

```python
from storage import PasswordStorage
from generator import PasswordGenerator
from crypto_utils import CryptoManager

# إنشاء مدير التخزين
storage = PasswordStorage("my_passwords.enc")
storage.initialize("my_master_password")

# إضافة كلمة مرور
storage.add_password(
    service="GitHub",
    username="developer",
    password="SecurePass123!",
    notes="حساب المطور الرئيسي"
)

# البحث
results = storage.search_passwords("github")
for entry in results:
    print(f"{entry['service']}: {entry['username']}")

# توليد كلمة مرور
generator = PasswordGenerator()
new_password = generator.generate(20, True, True, True)
print(f"كلمة مرور جديدة: {new_password}")
```

### تشفير نصوص مخصصة

```python
from crypto_utils import CryptoManager

# إنشاء مدير التشفير
crypto = CryptoManager("my_secret_key")

# تشفير
secret_message = "هذه رسالة سرية"
encrypted = crypto.encrypt(secret_message)
print(f"مشفر: {encrypted}")

# فك التشفير
decrypted = crypto.decrypt(encrypted)
print(f"فك التشفير: {decrypted}")
```

---

## التكامل مع سكريبتات أخرى

### مثال: سكريبت لتغيير كلمات المرور تلقائياً

```python
#!/usr/bin/env python3
"""
سكريبت لتحديث كلمات المرور القديمة
"""
from storage import PasswordStorage
from generator import PasswordGenerator
import getpass

def update_old_passwords():
    """تحديث جميع كلمات المرور"""
    
    # تسجيل الدخول
    master_pwd = getpass.getpass("Master Password: ")
    storage = PasswordStorage()
    storage.initialize(master_pwd)
    
    # مولد كلمات المرور
    generator = PasswordGenerator()
    
    # الحصول على جميع كلمات المرور
    passwords = storage.get_all_passwords()
    
    print(f"تحديث {len(passwords)} كلمة مرور...")
    
    for idx, entry in enumerate(passwords):
        # توليد كلمة مرور جديدة
        new_password = generator.generate(20)
        
        # تحديث
        storage.update_password(idx, password=new_password)
        
        print(f"✅ تم تحديث {entry['service']}")
        print(f"   كلمة المرور الجديدة: {new_password}")
    
    print("\n✅ تم تحديث جميع كلمات المرور!")

if __name__ == "__main__":
    update_old_passwords()
```

### مثال: تصدير لملف CSV

```python
#!/usr/bin/env python3
"""
تصدير كلمات المرور لملف CSV
"""
import csv
import getpass
from storage import PasswordStorage

def export_to_csv(output_file="passwords_export.csv"):
    """تصدير كلمات المرور لـ CSV"""
    
    master_pwd = getpass.getpass("Master Password: ")
    storage = PasswordStorage()
    
    if not storage.initialize(master_pwd):
        print("❌ كلمة مرور خاطئة!")
        return
    
    passwords = storage.get_all_passwords()
    
    with open(output_file, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=['service', 'username', 'password', 'notes'])
        writer.writeheader()
        writer.writerows(passwords)
    
    print(f"✅ تم التصدير إلى {output_file}")
    print(f"⚠️  احذف الملف بعد الاستخدام!")

if __name__ == "__main__":
    export_to_csv()
```

---

## النسخ الاحتياطي التلقائي

### سكريبت نسخ احتياطي يومي

```python
#!/usr/bin/env python3
"""
نسخ احتياطي تلقائي لملف كلمات المرور
"""
import shutil
import os
from datetime import datetime

def backup_passwords():
    """إنشاء نسخة احتياطية"""
    
    source = "passwords.enc"
    
    if not os.path.exists(source):
        print("❌ ملف كلمات المرور غير موجود!")
        return
    
    # إنشاء مجلد النسخ الاحتياطية
    backup_dir = "backups"
    os.makedirs(backup_dir, exist_ok=True)
    
    # اسم الملف مع التاريخ
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    backup_file = f"{backup_dir}/passwords_backup_{timestamp}.enc"
    
    # نسخ الملف
    shutil.copy2(source, backup_file)
    
    print(f"✅ تم إنشاء نسخة احتياطية: {backup_file}")
    
    # حذف النسخ القديمة (الاحتفاظ بآخر 7 نسخ)
    cleanup_old_backups(backup_dir, keep=7)

def cleanup_old_backups(backup_dir, keep=7):
    """حذف النسخ الاحتياطية القديمة"""
    
    backups = sorted([
        os.path.join(backup_dir, f) 
        for f in os.listdir(backup_dir) 
        if f.startswith("passwords_backup_")
    ])
    
    # حذف النسخ الزائدة
    if len(backups) > keep:
        for old_backup in backups[:-keep]:
            os.remove(old_backup)
            print(f"🗑️  تم حذف نسخة قديمة: {os.path.basename(old_backup)}")

if __name__ == "__main__":
    backup_passwords()
```

### جدولة النسخ الاحتياطي (Windows)

```batch
@echo off
REM backup_schedule.bat
cd C:\path\to\password-manager
python backup_script.py
```

ثم أضف مهمة في Task Scheduler:
```
schtasks /create /tn "Password Backup" /tr "C:\path\to\backup_schedule.bat" /sc daily /st 23:00
```

### جدولة النسخ الاحتياطي (Linux/Mac)

```bash
# إضافة إلى crontab
crontab -e

# تشغيل يومياً في الساعة 11 مساءً
0 23 * * * cd /path/to/password-manager && python3 backup_script.py
```

---

## تصدير واستيراد البيانات

### استيراد من CSV

```python
#!/usr/bin/env python3
"""
استيراد كلمات مرور من ملف CSV
"""
import csv
import getpass
from storage import PasswordStorage

def import_from_csv(input_file="passwords_import.csv"):
    """استيراد كلمات المرور من CSV"""
    
    master_pwd = getpass.getpass("Master Password: ")
    storage = PasswordStorage()
    
    if not storage.initialize(master_pwd):
        print("❌ كلمة مرور خاطئة!")
        return
    
    with open(input_file, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        count = 0
        
        for row in reader:
            storage.add_password(
                service=row['service'],
                username=row['username'],
                password=row['password'],
                notes=row.get('notes', '')
            )
            count += 1
            print(f"✅ تم استيراد: {row['service']}")
    
    print(f"\n✅ تم استيراد {count} كلمة مرور!")

if __name__ == "__main__":
    import_from_csv()
```

### تصدير لـ JSON

```python
#!/usr/bin/env python3
"""
تصدير كلمات المرور لملف JSON
"""
import json
import getpass
from storage import PasswordStorage

def export_to_json(output_file="passwords_export.json"):
    """تصدير كلمات المرور لـ JSON"""
    
    master_pwd = getpass.getpass("Master Password: ")
    storage = PasswordStorage()
    
    if not storage.initialize(master_pwd):
        print("❌ كلمة مرور خاطئة!")
        return
    
    passwords = storage.get_all_passwords()
    
    with open(output_file, 'w', encoding='utf-8') as f:
        json.dump(passwords, f, ensure_ascii=False, indent=2)
    
    print(f"✅ تم التصدير إلى {output_file}")
    print(f"⚠️  احذف الملف بعد الاستخدام!")

if __name__ == "__main__":
    export_to_json()
```

---

## أتمتة المهام

### فحص قوة جميع كلمات المرور

```python
#!/usr/bin/env python3
"""
فحص قوة جميع كلمات المرور المحفوظة
"""
import getpass
from storage import PasswordStorage
from generator import PasswordGenerator

def audit_passwords():
    """تدقيق قوة كلمات المرور"""
    
    master_pwd = getpass.getpass("Master Password: ")
    storage = PasswordStorage()
    
    if not storage.initialize(master_pwd):
        print("❌ كلمة مرور خاطئة!")
        return
    
    passwords = storage.get_all_passwords()
    generator = PasswordGenerator()
    
    print(f"\n📊 تدقيق {len(passwords)} كلمة مرور...\n")
    print("=" * 70)
    
    weak_passwords = []
    
    for idx, entry in enumerate(passwords):
        strength = generator.check_strength(entry['password'])
        
        status = "✅" if strength['score'] >= 5 else "⚠️" if strength['score'] >= 3 else "❌"
        
        print(f"{status} [{idx}] {entry['service']}")
        print(f"   القوة: {strength['strength']} ({strength['score']}/7)")
        
        if strength['score'] < 4:
            weak_passwords.append((idx, entry['service']))
        
        print()
    
    print("=" * 70)
    
    if weak_passwords:
        print(f"\n⚠️  تحذير: {len(weak_passwords)} كلمة مرور ضعيفة:")
        for idx, service in weak_passwords:
            print(f"   - [{idx}] {service}")
        print("\nيُنصح بتحديث هذه الكلمات!")
    else:
        print("\n✅ جميع كلمات المرور قوية!")

if __name__ == "__main__":
    audit_passwords()
```

### البحث عن كلمات مرور مكررة

```python
#!/usr/bin/env python3
"""
البحث عن كلمات مرور مكررة
"""
import getpass
from storage import PasswordStorage
from collections import Counter

def find_duplicates():
    """البحث عن كلمات مرور مكررة"""
    
    master_pwd = getpass.getpass("Master Password: ")
    storage = PasswordStorage()
    
    if not storage.initialize(master_pwd):
        print("❌ كلمة مرور خاطئة!")
        return
    
    passwords = storage.get_all_passwords()
    
    # عد كلمات المرور
    password_counts = Counter(entry['password'] for entry in passwords)
    
    # البحث عن المكررات
    duplicates = {pwd: count for pwd, count in password_counts.items() if count > 1}
    
    if not duplicates:
        print("✅ لا توجد كلمات مرور مكررة!")
        return
    
    print(f"\n⚠️  تحذير: تم العثور على {len(duplicates)} كلمة مرور مكررة:\n")
    
    for pwd, count in duplicates.items():
        print(f"كلمة المرور: {pwd}")
        print(f"مستخدمة في {count} خدمات:")
        
        for entry in passwords:
            if entry['password'] == pwd:
                print(f"   - {entry['service']} ({entry['username']})")
        
        print()
    
    print("⚠️  يُنصح بشدة باستخدام كلمة مرور فريدة لكل خدمة!")

if __name__ == "__main__":
    find_duplicates()
```

---

## نصائح متقدمة

### 1. استخدام متغيرات البيئة

```python
import os

# قراءة كلمة المرور من متغير بيئة (للأتمتة فقط!)
master_pwd = os.environ.get('MASTER_PASSWORD')

# ⚠️ تحذير: هذا غير آمن للاستخدام اليومي!
```

### 2. تشفير ملف النسخ الاحتياطي

```python
import zipfile
import pyminizip

def create_encrypted_backup():
    """إنشاء نسخة احتياطية مشفرة بـ ZIP"""
    
    pyminizip.compress(
        "passwords.enc",
        None,
        "backup.zip",
        "backup_password",
        5  # مستوى الضغط
    )
```

### 3. مزامنة مع السحابة

```python
# مثال باستخدام Dropbox API
import dropbox

def sync_to_dropbox(access_token):
    """مزامنة مع Dropbox"""
    
    dbx = dropbox.Dropbox(access_token)
    
    with open("passwords.enc", "rb") as f:
        dbx.files_upload(
            f.read(),
            "/passwords_backup.enc",
            mode=dropbox.files.WriteMode.overwrite
        )
    
    print("✅ تمت المزامنة مع Dropbox!")
```

---

## الأمان في الاستخدام المتقدم

⚠️ **تحذيرات مهمة:**

1. **لا تحفظ كلمة المرور الرئيسية في السكريبتات**
2. **احذف ملفات التصدير (CSV/JSON) فوراً بعد الاستخدام**
3. **شفّر النسخ الاحتياطية قبل رفعها للسحابة**
4. **استخدم HTTPS فقط للمزامنة السحابية**
5. **راجع أذونات الملفات على Linux/Mac**

---

**للمزيد من الأمثلة، راجع الكود المصدري! 🚀**
