# 🚀 بناء APK باستخدام GitHub Actions

## الملفات جاهزة! ✅

الملف `.github/workflows/build-apk.yml` موجود ويعمل.

---

## 📝 الخطوات:

### 1. إنشاء حساب GitHub (إذا لم يكن لديك)
- اذهب إلى: https://github.com
- اضغط "Sign up"
- أكمل التسجيل

### 2. إنشاء Repository جديد
- اضغط "New repository"
- الاسم: `password-manager`
- اختر "Public" أو "Private"
- اضغط "Create repository"

### 3. رفع المشروع

**الطريقة 1: باستخدام Git (الموصى بها)**

```bash
# في مجلد password-manager
cd password-manager

# تهيئة Git
git init

# إضافة جميع الملفات
git add .

# Commit
git commit -m "Password Manager - Initial commit"

# ربط بـ GitHub (استبدل USERNAME و REPO)
git remote add origin https://github.com/USERNAME/password-manager.git

# رفع الملفات
git branch -M main
git push -u origin main
```

**الطريقة 2: رفع يدوي (أسهل)**

1. اذهب لـ Repository على GitHub
2. اضغط "uploading an existing file"
3. اسحب جميع الملفات
4. اضغط "Commit changes"

### 4. تشغيل Workflow

1. اذهب لـ Repository
2. اضغط تبويب "Actions"
3. اضغط "Build Android APK"
4. اضغط "Run workflow"
5. اختر "main" branch
6. اضغط "Run workflow" الأخضر

### 5. انتظر البناء (20-30 دقيقة)

ستشاهد:
```
⏳ Building...
✅ Build successful!
```

### 6. تحميل APK

1. اضغط على Workflow المكتمل
2. انزل للأسفل → "Artifacts"
3. اضغط "password-manager-apk"
4. سيتم تحميل ملف ZIP
5. فك الضغط → ستجد ملف `.apk`

### 7. تثبيت على الأندرويد

**الطريقة 1: USB**
```bash
# انقل الملف للهاتف
adb install passwordmanager-1.0-debug.apk
```

**الطريقة 2: يدوياً**
1. انقل ملف APK للهاتف
2. افتح مدير الملفات
3. اضغط على ملف APK
4. اسمح بالتثبيت من مصادر غير معروفة
5. اضغط "تثبيت"

---

## 🎉 تم!

الآن لديك تطبيق أندرويد حقيقي!

---

## 🔄 للتحديثات المستقبلية:

```bash
# عدّل الملفات
# ثم:
git add .
git commit -m "Update"
git push

# سيتم بناء APK جديد تلقائياً!
```

---

## ⚠️ ملاحظات:

### GitHub Actions مجاني:
- ✅ 2000 دقيقة/شهر للحسابات المجانية
- ✅ كل بناء يستغرق ~30 دقيقة
- ✅ يمكنك بناء ~60 مرة/شهر

### إذا فشل البناء:
1. راجع سجلات الأخطاء في Actions
2. تأكد من جميع الملفات موجودة
3. تأكد من `buildozer.spec` صحيح

---

## 📱 حجم APK المتوقع:

```
~50-60 MB
```

---

## 🔐 الأمان:

### APK آمن تماماً:
- ✅ نفس التشفير AES-256
- ✅ البيانات محلية على الجهاز
- ✅ لا توجد خوادم خارجية
- ✅ مفتوح المصدر

---

## 🎯 الخلاصة:

```
1. ارفع المشروع على GitHub
2. شغّل Workflow
3. انتظر 30 دقيقة
4. حمّل APK
5. ثبّت على الأندرويد
6. استمتع!
```

---

**سهل ومجاني! 🚀**
