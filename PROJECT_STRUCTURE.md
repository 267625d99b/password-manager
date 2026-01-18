# 📁 هيكل المشروع - Project Structure

```
password-manager/
│
├── 🌐 تطبيق الويب (Web Application)
│   ├── app.py                    # خادم Flask الرئيسي
│   ├── templates/                # صفحات HTML
│   │   ├── login.html           # صفحة تسجيل الدخول
│   │   └── dashboard.html       # لوحة التحكم
│   └── static/                   # الملفات الثابتة
│       ├── style.css            # التصميم والألوان
│       └── script.js            # الوظائف التفاعلية
│
├── 💻 تطبيق سطر الأوامر (CLI Application)
│   └── password_manager.py      # البرنامج الرئيسي CLI
│
├── 🔧 المكونات الأساسية (Core Components)
│   ├── crypto_utils.py          # التشفير AES-256
│   ├── storage.py               # إدارة التخزين
│   └── generator.py             # توليد كلمات المرور
│
├── 📚 التوثيق (Documentation)
│   ├── README.md                # الدليل الرئيسي
│   ├── README_WEB.md            # دليل تطبيق الويب
│   ├── HOW_TO_RUN.md            # كيفية التشغيل
│   ├── QUICKSTART.md            # البدء السريع
│   ├── SECURITY.md              # معلومات الأمان
│   ├── TECHNICAL.md             # التوثيق الفني
│   ├── ADVANCED.md              # الاستخدام المتقدم
│   └── PROJECT_STRUCTURE.md     # هذا الملف
│
├── 🧪 الاختبار (Testing)
│   └── test_example.py          # اختبارات تلقائية
│
├── 🚀 ملفات التشغيل (Launch Files)
│   ├── start_web.bat            # تشغيل الويب (Windows)
│   └── start_web.sh             # تشغيل الويب (Linux/Mac)
│
├── ⚙️ الإعدادات (Configuration)
│   ├── requirements.txt         # المكتبات المطلوبة
│   └── .gitignore              # ملفات Git المستبعدة
│
└── 💾 البيانات (Data - يُنشأ تلقائياً)
    └── passwords.enc            # ملف البيانات المشفر
```

---

## 🔍 تفاصيل الملفات

### تطبيق الويب

#### `app.py` (خادم Flask)
- إدارة الجلسات
- API endpoints
- المصادقة والأمان
- **الحجم**: ~200 سطر

#### `templates/login.html`
- صفحة تسجيل الدخول
- تصميم عصري
- نموذج آمن
- **الحجم**: ~100 سطر

#### `templates/dashboard.html`
- لوحة التحكم الرئيسية
- عرض كلمات المرور
- نماذج الإضافة/التعديل
- **الحجم**: ~250 سطر

#### `static/style.css`
- تصميم كامل
- ألوان داكنة
- متجاوب
- **الحجم**: ~600 سطر

#### `static/script.js`
- وظائف تفاعلية
- AJAX requests
- إدارة النماذج
- **الحجم**: ~500 سطر

---

### المكونات الأساسية

#### `crypto_utils.py`
```python
class CryptoManager:
    - encrypt()      # تشفير النص
    - decrypt()      # فك التشفير
    - _derive_key()  # توليد المفتاح
```
**التشفير**: AES-256-CBC

#### `storage.py`
```python
class PasswordStorage:
    - add_password()      # إضافة
    - get_all_passwords() # عرض الكل
    - search_passwords()  # بحث
    - update_password()   # تحديث
    - delete_password()   # حذف
```
**التخزين**: JSON مشفر

#### `generator.py`
```python
class PasswordGenerator:
    - generate()        # توليد كلمة مرور
    - check_strength()  # فحص القوة
```
**الأمان**: secrets module

---

## 🎯 نقاط الدخول (Entry Points)

### تطبيق الويب:
```bash
python app.py
→ http://localhost:5000
```

### تطبيق CLI:
```bash
python password_manager.py
→ قائمة تفاعلية في Terminal
```

### الاختبارات:
```bash
python test_example.py
→ اختبار جميع المكونات
```

---

## 📊 إحصائيات المشروع

| المكون | عدد الملفات | الأسطر |
|--------|-------------|---------|
| Python | 6 | ~1,500 |
| HTML | 2 | ~350 |
| CSS | 1 | ~600 |
| JavaScript | 1 | ~500 |
| Markdown | 8 | ~2,000 |
| **المجموع** | **18** | **~4,950** |

---

## 🔄 تدفق البيانات (Data Flow)

### تطبيق الويب:
```
المتصفح (Browser)
    ↓ HTTP Request
Flask Server (app.py)
    ↓ API Call
Storage Manager (storage.py)
    ↓ Encrypt/Decrypt
Crypto Manager (crypto_utils.py)
    ↓ Read/Write
Encrypted File (passwords.enc)
```

### تطبيق CLI:
```
Terminal
    ↓ User Input
CLI Interface (password_manager.py)
    ↓ Function Call
Storage Manager (storage.py)
    ↓ Encrypt/Decrypt
Crypto Manager (crypto_utils.py)
    ↓ Read/Write
Encrypted File (passwords.enc)
```

---

## 🛠️ التقنيات المستخدمة

### Backend:
- **Python 3.7+**
- **Flask** - إطار الويب
- **cryptography** - التشفير
- **Flask-Session** - إدارة الجلسات

### Frontend:
- **HTML5** - الهيكل
- **CSS3** - التصميم
- **JavaScript (Vanilla)** - التفاعل
- **SVG** - الأيقونات

### الأمان:
- **AES-256-CBC** - التشفير
- **SHA-256** - توليد المفتاح
- **PKCS7** - الحشو
- **secrets** - التوليد العشوائي

---

## 📦 الحجم الإجمالي

```
الكود المصدري:     ~50 KB
التوثيق:           ~100 KB
المكتبات:          ~5 MB (بعد التثبيت)
المجموع:           ~5.15 MB
```

---

## 🚀 التطوير المستقبلي

### المخطط:
```
password-manager/
├── [موجود] CLI + Web
├── [قريباً] Desktop GUI (Tkinter/PyQt)
├── [قريباً] Mobile App (Kivy)
├── [قريباً] Browser Extension
└── [قريباً] Cloud Sync
```

---

**المشروع منظم ومرتب وجاهز للاستخدام والتطوير! 🎉**
