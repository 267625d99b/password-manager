[app]

# اسم التطبيق
title = Password Manager

# اسم الحزمة
package.name = passwordmanager

# اسم المجال
package.domain = org.passwordmanager

# المصدر الرئيسي
source.dir = .
source.include_exts = py,png,jpg,kv,atlas,md,enc

# الملف الرئيسي
source.main = mobile_app.py

# الإصدار
version = 1.0

# المتطلبات
requirements = python3,kivy,cryptography

# الأذونات
android.permissions = WRITE_EXTERNAL_STORAGE,READ_EXTERNAL_STORAGE

# الأيقونة (اختياري)
#icon.filename = %(source.dir)s/icon.png

# شاشة البداية (اختياري)
#presplash.filename = %(source.dir)s/presplash.png

# التوجيه
orientation = portrait

# الخدمات
#services = NAME:ENTRYPOINT_TO_PY,NAME2:ENTRYPOINT2_TO_PY

# الدعم الكامل للشاشة
fullscreen = 0

# معمارية Android
android.arch = armeabi-v7a

# إصدار Android API
android.api = 31
android.minapi = 21
android.ndk = 25b
android.sdk = 31

# تفعيل AndroidX
android.enable_androidx = True

# قبول رخصة SDK
android.accept_sdk_license = True

# تفعيل التشفير
android.add_src = 

# اللون الرئيسي
#android.presplash_color = #FFFFFF

[buildozer]

# مستوى السجل (0 = error only, 1 = info, 2 = debug)
log_level = 2

# عرض التحذيرات
warn_on_root = 1
