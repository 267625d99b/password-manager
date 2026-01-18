#!/usr/bin/env python3
"""
مدير كلمات المرور - Password Manager CLI
أداة قوية لإدارة كلمات المرور بشكل آمن ومشفر
"""
import sys
import getpass
from colorama import init, Fore, Style
import pyperclip
from storage import PasswordStorage
from generator import PasswordGenerator

# تهيئة colorama
init(autoreset=True)


class PasswordManagerCLI:
    """واجهة سطر الأوامر لمدير كلمات المرور"""
    
    def __init__(self):
        self.storage = PasswordStorage()
        self.generator = PasswordGenerator()
        self.authenticated = False
    
    def print_banner(self):
        """طباعة شعار البرنامج"""
        banner = f"""
{Fore.CYAN}╔═══════════════════════════════════════════════════════╗
║                                                       ║
║          🔐 مدير كلمات المرور المشفر 🔐              ║
║                                                       ║
║              Password Manager CLI v1.0                ║
║                                                       ║
╚═══════════════════════════════════════════════════════╝{Style.RESET_ALL}
"""
        print(banner)
    
    def authenticate(self):
        """المصادقة باستخدام كلمة المرور الرئيسية"""
        print(f"\n{Fore.YELLOW}🔑 أدخل كلمة المرور الرئيسية:{Style.RESET_ALL}")
        master_password = getpass.getpass("Master Password: ")
        
        if not master_password:
            print(f"{Fore.RED}❌ كلمة المرور فارغة!{Style.RESET_ALL}")
            return False
        
        if self.storage.initialize(master_password):
            self.authenticated = True
            print(f"{Fore.GREEN}✅ تم تسجيل الدخول بنجاح!{Style.RESET_ALL}")
            return True
        else:
            print(f"{Fore.RED}❌ كلمة المرور الرئيسية خاطئة!{Style.RESET_ALL}")
            return False
    
    def print_menu(self):
        """طباعة القائمة الرئيسية"""
        menu = f"""
{Fore.CYAN}═══════════════ القائمة الرئيسية ═══════════════{Style.RESET_ALL}

{Fore.GREEN}1.{Style.RESET_ALL} إضافة كلمة مرور جديدة
{Fore.GREEN}2.{Style.RESET_ALL} عرض جميع كلمات المرور
{Fore.GREEN}3.{Style.RESET_ALL} البحث عن كلمة مرور
{Fore.GREEN}4.{Style.RESET_ALL} تحديث كلمة مرور
{Fore.GREEN}5.{Style.RESET_ALL} حذف كلمة مرور
{Fore.GREEN}6.{Style.RESET_ALL} توليد كلمة مرور قوية
{Fore.GREEN}7.{Style.RESET_ALL} فحص قوة كلمة مرور
{Fore.GREEN}0.{Style.RESET_ALL} خروج

{Fore.CYAN}═══════════════════════════════════════════════════{Style.RESET_ALL}
"""
        print(menu)
    
    def add_password(self):
        """إضافة كلمة مرور جديدة"""
        print(f"\n{Fore.CYAN}➕ إضافة كلمة مرور جديدة{Style.RESET_ALL}")
        print("─" * 50)
        
        service = input("اسم الخدمة (مثال: Gmail, Facebook): ").strip()
        if not service:
            print(f"{Fore.RED}❌ اسم الخدمة مطلوب!{Style.RESET_ALL}")
            return
        
        username = input("اسم المستخدم/البريد الإلكتروني: ").strip()
        if not username:
            print(f"{Fore.RED}❌ اسم المستخدم مطلوب!{Style.RESET_ALL}")
            return
        
        print("\nاختر طريقة إدخال كلمة المرور:")
        print("1. إدخال يدوي")
        print("2. توليد تلقائي")
        
        choice = input("اختيارك (1/2): ").strip()
        
        if choice == "2":
            length = input("طول كلمة المرور (افتراضي: 16): ").strip()
            length = int(length) if length.isdigit() else 16
            password = self.generator.generate(length)
            print(f"\n{Fore.GREEN}✨ كلمة المرور المولدة: {password}{Style.RESET_ALL}")
        else:
            password = getpass.getpass("كلمة المرور: ")
            if not password:
                print(f"{Fore.RED}❌ كلمة المرور مطلوبة!{Style.RESET_ALL}")
                return
        
        notes = input("ملاحظات (اختياري): ").strip()
        
        if self.storage.add_password(service, username, password, notes):
            print(f"\n{Fore.GREEN}✅ تم حفظ كلمة المرور بنجاح!{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.RED}❌ فشل حفظ كلمة المرور!{Style.RESET_ALL}")

    def view_all_passwords(self):
        """عرض جميع كلمات المرور"""
        passwords = self.storage.get_all_passwords()
        
        if not passwords:
            print(f"\n{Fore.YELLOW}📭 لا توجد كلمات مرور محفوظة{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}📋 جميع كلمات المرور ({len(passwords)}){Style.RESET_ALL}")
        print("═" * 80)
        
        for idx, entry in enumerate(passwords):
            print(f"\n{Fore.GREEN}[{idx}]{Style.RESET_ALL} {Fore.YELLOW}{entry['service']}{Style.RESET_ALL}")
            print(f"    👤 المستخدم: {entry['username']}")
            print(f"    🔑 كلمة المرور: {'*' * 12}")
            if entry.get('notes'):
                print(f"    📝 ملاحظات: {entry['notes']}")
        
        print("\n" + "═" * 80)
        
        # خيار عرض كلمة مرور محددة
        show = input(f"\n{Fore.CYAN}هل تريد عرض كلمة مرور محددة؟ (رقم/n): {Style.RESET_ALL}").strip()
        
        if show.lower() != 'n' and show.isdigit():
            idx = int(show)
            self.show_password_details(idx)
    
    def show_password_details(self, index: int):
        """عرض تفاصيل كلمة مرور محددة"""
        entry = self.storage.get_password(index)
        
        if not entry:
            print(f"{Fore.RED}❌ رقم غير صحيح!{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.CYAN}🔍 تفاصيل كلمة المرور{Style.RESET_ALL}")
        print("─" * 50)
        print(f"الخدمة: {Fore.YELLOW}{entry['service']}{Style.RESET_ALL}")
        print(f"المستخدم: {entry['username']}")
        print(f"كلمة المرور: {Fore.GREEN}{entry['password']}{Style.RESET_ALL}")
        if entry.get('notes'):
            print(f"ملاحظات: {entry['notes']}")
        
        # نسخ لللحافظة
        copy = input(f"\n{Fore.CYAN}نسخ كلمة المرور للحافظة؟ (y/n): {Style.RESET_ALL}").strip().lower()
        if copy == 'y':
            try:
                pyperclip.copy(entry['password'])
                print(f"{Fore.GREEN}✅ تم النسخ للحافظة!{Style.RESET_ALL}")
            except:
                print(f"{Fore.YELLOW}⚠️  فشل النسخ للحافظة{Style.RESET_ALL}")
    
    def search_passwords(self):
        """البحث عن كلمات مرور"""
        query = input(f"\n{Fore.CYAN}🔍 أدخل كلمة البحث: {Style.RESET_ALL}").strip()
        
        if not query:
            print(f"{Fore.RED}❌ كلمة البحث فارغة!{Style.RESET_ALL}")
            return
        
        results = self.storage.search_passwords(query)
        
        if not results:
            print(f"\n{Fore.YELLOW}📭 لم يتم العثور على نتائج{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.GREEN}✅ تم العثور على {len(results)} نتيجة:{Style.RESET_ALL}")
        print("═" * 80)
        
        for idx, entry in enumerate(results):
            # البحث عن الفهرس الأصلي
            original_idx = self.storage.get_all_passwords().index(entry)
            print(f"\n{Fore.GREEN}[{original_idx}]{Style.RESET_ALL} {Fore.YELLOW}{entry['service']}{Style.RESET_ALL}")
            print(f"    👤 المستخدم: {entry['username']}")
            print(f"    🔑 كلمة المرور: {'*' * 12}")
            if entry.get('notes'):
                print(f"    📝 ملاحظات: {entry['notes']}")
        
        print("\n" + "═" * 80)
        
        show = input(f"\n{Fore.CYAN}عرض تفاصيل كلمة مرور؟ (رقم/n): {Style.RESET_ALL}").strip()
        
        if show.lower() != 'n' and show.isdigit():
            self.show_password_details(int(show))
    
    def update_password(self):
        """تحديث كلمة مرور موجودة"""
        self.view_all_passwords()
        
        index = input(f"\n{Fore.CYAN}أدخل رقم كلمة المرور للتحديث: {Style.RESET_ALL}").strip()
        
        if not index.isdigit():
            print(f"{Fore.RED}❌ رقم غير صحيح!{Style.RESET_ALL}")
            return
        
        index = int(index)
        entry = self.storage.get_password(index)
        
        if not entry:
            print(f"{Fore.RED}❌ رقم غير صحيح!{Style.RESET_ALL}")
            return
        
        print(f"\n{Fore.YELLOW}اترك الحقل فارغاً للإبقاء على القيمة الحالية{Style.RESET_ALL}")
        
        service = input(f"اسم الخدمة [{entry['service']}]: ").strip()
        username = input(f"اسم المستخدم [{entry['username']}]: ").strip()
        
        print("\nتحديث كلمة المرور:")
        print("1. إبقاء الحالية")
        print("2. إدخال جديدة")
        print("3. توليد جديدة")
        
        pwd_choice = input("اختيارك (1/2/3): ").strip()
        password = None
        
        if pwd_choice == "2":
            password = getpass.getpass("كلمة المرور الجديدة: ")
        elif pwd_choice == "3":
            length = input("طول كلمة المرور (افتراضي: 16): ").strip()
            length = int(length) if length.isdigit() else 16
            password = self.generator.generate(length)
            print(f"\n{Fore.GREEN}✨ كلمة المرور المولدة: {password}{Style.RESET_ALL}")
        
        notes = input(f"ملاحظات [{entry.get('notes', '')}]: ").strip()
        
        # تحديث فقط الحقول المدخلة
        if self.storage.update_password(
            index,
            service if service else None,
            username if username else None,
            password if password else None,
            notes if notes else None
        ):
            print(f"\n{Fore.GREEN}✅ تم التحديث بنجاح!{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.RED}❌ فشل التحديث!{Style.RESET_ALL}")
    
    def delete_password(self):
        """حذف كلمة مرور"""
        self.view_all_passwords()
        
        index = input(f"\n{Fore.CYAN}أدخل رقم كلمة المرور للحذف: {Style.RESET_ALL}").strip()
        
        if not index.isdigit():
            print(f"{Fore.RED}❌ رقم غير صحيح!{Style.RESET_ALL}")
            return
        
        index = int(index)
        entry = self.storage.get_password(index)
        
        if not entry:
            print(f"{Fore.RED}❌ رقم غير صحيح!{Style.RESET_ALL}")
            return
        
        confirm = input(f"\n{Fore.RED}⚠️  هل أنت متأكد من حذف '{entry['service']}'? (yes/n): {Style.RESET_ALL}").strip().lower()
        
        if confirm == 'yes':
            if self.storage.delete_password(index):
                print(f"\n{Fore.GREEN}✅ تم الحذف بنجاح!{Style.RESET_ALL}")
            else:
                print(f"\n{Fore.RED}❌ فشل الحذف!{Style.RESET_ALL}")
        else:
            print(f"\n{Fore.YELLOW}تم الإلغاء{Style.RESET_ALL}")
    
    def generate_password_menu(self):
        """قائمة توليد كلمة مرور"""
        print(f"\n{Fore.CYAN}✨ توليد كلمة مرور قوية{Style.RESET_ALL}")
        print("─" * 50)
        
        length = input("طول كلمة المرور (افتراضي: 16): ").strip()
        length = int(length) if length.isdigit() else 16
        
        use_symbols = input("استخدام رموز خاصة؟ (Y/n): ").strip().lower() != 'n'
        use_numbers = input("استخدام أرقام؟ (Y/n): ").strip().lower() != 'n'
        use_uppercase = input("استخدام أحرف كبيرة؟ (Y/n): ").strip().lower() != 'n'
        
        password = self.generator.generate(length, use_symbols, use_numbers, use_uppercase)
        
        print(f"\n{Fore.GREEN}✨ كلمة المرور المولدة:{Style.RESET_ALL}")
        print(f"{Fore.YELLOW}{password}{Style.RESET_ALL}")
        
        # فحص القوة
        strength = self.generator.check_strength(password)
        print(f"\n{Fore.CYAN}📊 قوة كلمة المرور: {strength['strength']} ({strength['score']}/{strength['max_score']}){Style.RESET_ALL}")
        
        # نسخ للحافظة
        copy = input(f"\n{Fore.CYAN}نسخ للحافظة؟ (y/n): {Style.RESET_ALL}").strip().lower()
        if copy == 'y':
            try:
                pyperclip.copy(password)
                print(f"{Fore.GREEN}✅ تم النسخ للحافظة!{Style.RESET_ALL}")
            except:
                print(f"{Fore.YELLOW}⚠️  فشل النسخ للحافظة{Style.RESET_ALL}")
    
    def check_password_strength(self):
        """فحص قوة كلمة مرور"""
        print(f"\n{Fore.CYAN}🔍 فحص قوة كلمة المرور{Style.RESET_ALL}")
        print("─" * 50)
        
        password = getpass.getpass("أدخل كلمة المرور: ")
        
        if not password:
            print(f"{Fore.RED}❌ كلمة المرور فارغة!{Style.RESET_ALL}")
            return
        
        strength = self.generator.check_strength(password)
        
        print(f"\n{Fore.CYAN}📊 نتائج الفحص:{Style.RESET_ALL}")
        print("─" * 50)
        print(f"القوة: {Fore.YELLOW}{strength['strength']}{Style.RESET_ALL}")
        print(f"النقاط: {strength['score']}/{strength['max_score']}")
        print(f"الطول: {strength['length']} حرف")
        print(f"أحرف صغيرة: {'✅' if strength['has_lowercase'] else '❌'}")
        print(f"أحرف كبيرة: {'✅' if strength['has_uppercase'] else '❌'}")
        print(f"أرقام: {'✅' if strength['has_numbers'] else '❌'}")
        print(f"رموز خاصة: {'✅' if strength['has_symbols'] else '❌'}")
        
        if strength['score'] < 4:
            print(f"\n{Fore.RED}⚠️  كلمة المرور ضعيفة! يُنصح بتحسينها{Style.RESET_ALL}")
    
    def run(self):
        """تشغيل البرنامج"""
        self.print_banner()
        
        if not self.authenticate():
            print(f"\n{Fore.RED}فشل تسجيل الدخول. الخروج...{Style.RESET_ALL}")
            sys.exit(1)
        
        while True:
            self.print_menu()
            choice = input(f"{Fore.CYAN}اختر عملية (0-7): {Style.RESET_ALL}").strip()
            
            if choice == '1':
                self.add_password()
            elif choice == '2':
                self.view_all_passwords()
            elif choice == '3':
                self.search_passwords()
            elif choice == '4':
                self.update_password()
            elif choice == '5':
                self.delete_password()
            elif choice == '6':
                self.generate_password_menu()
            elif choice == '7':
                self.check_password_strength()
            elif choice == '0':
                print(f"\n{Fore.GREEN}👋 شكراً لاستخدامك مدير كلمات المرور!{Style.RESET_ALL}")
                sys.exit(0)
            else:
                print(f"\n{Fore.RED}❌ اختيار غير صحيح!{Style.RESET_ALL}")
            
            input(f"\n{Fore.YELLOW}اضغط Enter للمتابعة...{Style.RESET_ALL}")


def main():
    """نقطة البداية"""
    try:
        app = PasswordManagerCLI()
        app.run()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}تم إيقاف البرنامج{Style.RESET_ALL}")
        sys.exit(0)
    except Exception as e:
        print(f"\n{Fore.RED}خطأ: {e}{Style.RESET_ALL}")
        sys.exit(1)


if __name__ == "__main__":
    main()
