# 🐧 بناء APK باستخدام WSL على Windows

## ما هو WSL؟

Windows Subsystem for Linux - يتيح لك تشغيل Linux على Windows!

---

## 📝 الخطوات الكاملة:

### 1. تثبيت WSL

**افتح PowerShell كمسؤول:**

```powershell
# تثبيت WSL
wsl --install

# أو إذا كان مثبتاً، ثبّت Ubuntu
wsl --install -d Ubuntu
```

**أعد تشغيل الكمبيوتر**

### 2. إعداد Ubuntu

**افتح Ubuntu من قائمة Start:**

```bash
# سيطلب منك إنشاء username و password
# أدخلهما واحفظهما

# تحديث النظام
sudo apt-get update
sudo apt-get upgrade -y
```

### 3. تثبيت المتطلبات

```bash
# تثبيت Python والأدوات الأساسية
sudo apt-get install -y \
    python3 \
    python3-pip \
    build-essential \
    git \
    python3-dev \
    ffmpeg \
    libsdl2-dev \
    libsdl2-image-dev \
    libsdl2-mixer-dev \
    libsdl2-ttf-dev \
    libportmidi-dev \
    libswscale-dev \
    libavformat-dev \
    libavcodec-dev \
    zlib1g-dev \
    openjdk-17-jdk \
    unzip \
    zip

# تثبيت Buildozer
pip3 install --upgrade pip
pip3 install buildozer cython==0.29.33
```

### 4. نسخ المشروع لـ WSL

```bash
# إنشاء مجلد
mkdir -p ~/projects
cd ~/projects

# نسخ من Windows (استبدل USERNAME)
cp -r /mnt/c/Users/USERNAME/path/to/password-manager .

# أو استنساخ من GitHub
git clone https://github.com/YOUR_USERNAME/password-manager.git

cd password-manager
```

### 5. بناء APK

```bash
# التأكد من الأذونات
chmod +x buildozer.spec

# بناء APK (أول مرة تستغرق 30-45 دقيقة)
buildozer android debug

# ستشاهد:
# Downloading Android SDK...
# Downloading Android NDK...
# Building...
# ✅ APK created successfully!
```

### 6. العثور على APK

```bash
# الملف سيكون في:
ls -lh bin/

# ستجد:
# passwordmanager-1.0-debug.apk
```

### 7. نسخ APK لـ Windows

```bash
# نسخ لسطح المكتب (استبدل USERNAME)
cp bin/passwordmanager-1.0-debug.apk /mnt/c/Users/USERNAME/Desktop/

# أو لمجلد Downloads
cp bin/passwordmanager-1.0-debug.apk /mnt/c/Users/USERNAME/Downloads/
```

### 8. تثبيت على الأندرويد

**الطريقة 1: USB + ADB**

```bash
# تثبيت ADB على WSL
sudo apt-get install -y android-tools-adb

# توصيل الهاتف بـ USB
# تفعيل USB Debugging على الهاتف

# التثبيت
adb install bin/passwordmanager-1.0-debug.apk
```

**الطريقة 2: يدوياً**
1. انقل APK من Desktop للهاتف
2. افتح مدير الملفات على الهاتف
3. اضغط على APK
4. اسمح بالتثبيت
5. ثبّت

---

## 🔄 للبناء مرة أخرى:

```bash
# بعد تعديل الملفات
cd ~/projects/password-manager

# مسح البناء السابق (اختياري)
buildozer android clean

# بناء جديد (أسرع - 5-10 دقائق)
buildozer android debug
```

---

## 🐛 حل المشاكل:

### المشكلة: "Command not found: buildozer"

```bash
# أضف للـ PATH
echo 'export PATH=$PATH:~/.local/bin' >> ~/.bashrc
source ~/.bashrc
```

### المشكلة: "Java not found"

```bash
# تثبيت Java
sudo apt-get install -y openjdk-17-jdk

# تعيين JAVA_HOME
echo 'export JAVA_HOME=/usr/lib/jvm/java-17-openjdk-amd64' >> ~/.bashrc
source ~/.bashrc
```

### المشكلة: "Build failed"

```bash
# مسح الكاش
buildozer android clean

# حذف مجلد .buildozer
rm -rf .buildozer

# إعادة البناء
buildozer android debug
```

### المشكلة: "Permission denied"

```bash
# إصلاح الأذونات
chmod -R 755 .
```

---

## 📊 المتطلبات:

### المساحة:
- ✅ 10 GB على الأقل

### الذاكرة:
- ✅ 4 GB RAM على الأقل

### الوقت:
- ⏱️ أول بناء: 30-45 دقيقة
- ⏱️ البناءات التالية: 5-10 دقائق

---

## 💡 نصائح:

### لتسريع البناء:

```bash
# استخدام عدة نوى
buildozer android debug -j 4
```

### للحصول على معلومات أكثر:

```bash
# وضع verbose
buildozer -v android debug
```

### لبناء Release (للنشر):

```bash
# بناء release
buildozer android release

# ستحتاج لتوقيع APK
```

---

## 🎯 الخلاصة:

```bash
# 1. تثبيت WSL
wsl --install

# 2. تثبيت المتطلبات
sudo apt-get install ...
pip3 install buildozer

# 3. نسخ المشروع
cp -r /mnt/c/... ~/projects/

# 4. البناء
cd ~/projects/password-manager
buildozer android debug

# 5. نسخ APK
cp bin/*.apk /mnt/c/Users/USERNAME/Desktop/

# 6. تثبيت على الأندرويد
```

---

## 🆚 WSL vs GitHub Actions:

| الميزة | WSL | GitHub Actions |
|--------|-----|----------------|
| السهولة | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| الوقت | 1 ساعة إعداد | 5 دقائق إعداد |
| البناء | محلي | سحابي |
| الإنترنت | يحتاج للتحميل | يحتاج للرفع |
| التكرار | سريع | بطيء |

---

**WSL خيار ممتاز إذا تريد بناء محلي! 🐧**
