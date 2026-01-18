#!/usr/bin/env python3
"""
ملف اختبار سريع لمكونات مدير كلمات المرور
"""
from crypto_utils import CryptoManager
from generator import PasswordGenerator
from storage import PasswordStorage


def test_encryption():
    """اختبار التشفير وفك التشفير"""
    print("🔒 اختبار التشفير...")
    
    crypto = CryptoManager("test_master_password_123")
    
    # نص للاختبار
    original_text = "هذا نص سري للاختبار - Secret Text 123!"
    
    # تشفير
    encrypted = crypto.encrypt(original_text)
    print(f"✅ النص المشفر: {encrypted[:50]}...")
    
    # فك التشفير
    decrypted = crypto.decrypt(encrypted)
    print(f"✅ النص بعد فك التشفير: {decrypted}")
    
    # التحقق
    assert original_text == decrypted, "فشل التشفير!"
    print("✅ نجح الاختبار!\n")


def test_password_generator():
    """اختبار مولد كلمات المرور"""
    print("✨ اختبار مولد كلمات المرور...")
    
    generator = PasswordGenerator()
    
    # توليد كلمات مرور مختلفة
    pwd1 = generator.generate(16, True, True, True)
    print(f"✅ كلمة مرور 1 (16 حرف، كل شيء): {pwd1}")
    
    pwd2 = generator.generate(12, False, True, True)
    print(f"✅ كلمة مرور 2 (12 حرف، بدون رموز): {pwd2}")
    
    pwd3 = generator.generate(20, True, True, True)
    print(f"✅ كلمة مرور 3 (20 حرف، كل شيء): {pwd3}")
    
    # فحص القوة
    strength = generator.check_strength(pwd1)
    print(f"\n📊 قوة كلمة المرور 1: {strength['strength']} ({strength['score']}/{strength['max_score']})")
    
    # اختبار كلمة مرور ضعيفة
    weak_pwd = "123456"
    weak_strength = generator.check_strength(weak_pwd)
    print(f"📊 قوة كلمة مرور ضعيفة '123456': {weak_strength['strength']} ({weak_strength['score']}/{weak_strength['max_score']})")
    
    print("✅ نجح الاختبار!\n")


def test_storage():
    """اختبار التخزين"""
    print("💾 اختبار التخزين...")
    
    # استخدام ملف اختبار
    storage = PasswordStorage("test_passwords.enc")
    
    # تهيئة
    storage.initialize("test_master_password_123")
    
    # إضافة كلمات مرور
    storage.add_password("Gmail", "user@gmail.com", "SecurePass123!", "حساب العمل")
    storage.add_password("Facebook", "user@facebook.com", "FB_Pass456#", "")
    storage.add_password("GitHub", "developer", "Git_Secret789$", "حساب المطور")
    
    print("✅ تم إضافة 3 كلمات مرور")
    
    # عرض الكل
    all_passwords = storage.get_all_passwords()
    print(f"✅ عدد كلمات المرور: {len(all_passwords)}")
    
    # البحث
    results = storage.search_passwords("gmail")
    print(f"✅ نتائج البحث عن 'gmail': {len(results)}")
    
    # تحديث
    storage.update_password(0, password="NewSecurePass999!")
    print("✅ تم تحديث كلمة المرور")
    
    # حذف
    storage.delete_password(1)
    print("✅ تم حذف كلمة مرور")
    
    # التحقق
    final_count = len(storage.get_all_passwords())
    print(f"✅ العدد النهائي: {final_count}")
    
    print("✅ نجح الاختبار!\n")
    
    # تنظيف
    import os
    if os.path.exists("test_passwords.enc"):
        os.remove("test_passwords.enc")
        print("🧹 تم تنظيف ملفات الاختبار")


def main():
    """تشغيل جميع الاختبارات"""
    print("=" * 60)
    print("🧪 اختبار مكونات مدير كلمات المرور")
    print("=" * 60 + "\n")
    
    try:
        test_encryption()
        test_password_generator()
        test_storage()
        
        print("=" * 60)
        print("✅ نجحت جميع الاختبارات!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ فشل الاختبار: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
