"""
تطبيق جوال لمدير كلمات المرور
Mobile Password Manager App using Kivy
"""
from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.scrollview import ScrollView
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.popup import Popup
from kivy.core.clipboard import Clipboard
from kivy.core.window import Window
from kivy.metrics import dp
from storage import PasswordStorage
from generator import PasswordGenerator

# تعيين حجم النافذة (للاختبار على Desktop)
Window.size = (360, 640)


class LoginScreen(Screen):
    """شاشة تسجيل الدخول"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'login'
        
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15))
        
        # الشعار
        logo = Label(
            text='🔐',
            font_size='80sp',
            size_hint_y=0.3
        )
        layout.add_widget(logo)
        
        # العنوان
        title = Label(
            text='مدير كلمات المرور',
            font_size='24sp',
            size_hint_y=0.1,
            bold=True
        )
        layout.add_widget(title)
        
        # حقل كلمة المرور
        self.password_input = TextInput(
            hint_text='كلمة المرور الرئيسية',
            password=True,
            multiline=False,
            size_hint_y=0.1,
            font_size='18sp'
        )
        layout.add_widget(self.password_input)
        
        # زر تسجيل الدخول
        login_btn = Button(
            text='تسجيل الدخول',
            size_hint_y=0.1,
            font_size='18sp',
            background_color=(0.39, 0.4, 0.95, 1)
        )
        login_btn.bind(on_press=self.login)
        layout.add_widget(login_btn)
        
        # مساحة فارغة
        layout.add_widget(Label(size_hint_y=0.4))
        
        self.add_widget(layout)
    
    def login(self, instance):
        """تسجيل الدخول"""
        master_password = self.password_input.text
        
        if not master_password:
            self.show_popup('خطأ', 'كلمة المرور مطلوبة')
            return
        
        storage = PasswordStorage()
        if storage.initialize(master_password):
            app = App.get_running_app()
            app.storage = storage
            app.master_password = master_password
            self.manager.current = 'main'
        else:
            self.show_popup('خطأ', 'كلمة المرور الرئيسية خاطئة')
    
    def show_popup(self, title, message):
        """عرض رسالة منبثقة"""
        popup = Popup(
            title=title,
            content=Label(text=message),
            size_hint=(0.8, 0.3)
        )
        popup.open()


class MainScreen(Screen):
    """الشاشة الرئيسية"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'main'
        
        layout = BoxLayout(orientation='vertical')
        
        # شريط العنوان
        header = BoxLayout(size_hint_y=0.1, padding=dp(10))
        header.add_widget(Label(
            text='🔐 كلمات المرور',
            font_size='20sp',
            bold=True
        ))
        
        # زر الإضافة
        add_btn = Button(
            text='+',
            size_hint_x=0.2,
            font_size='30sp',
            background_color=(0.39, 0.4, 0.95, 1)
        )
        add_btn.bind(on_press=self.show_add_screen)
        header.add_widget(add_btn)
        
        layout.add_widget(header)
        
        # قائمة كلمات المرور
        self.scroll = ScrollView(size_hint=(1, 0.8))
        self.passwords_layout = GridLayout(
            cols=1,
            spacing=dp(10),
            padding=dp(10),
            size_hint_y=None
        )
        self.passwords_layout.bind(minimum_height=self.passwords_layout.setter('height'))
        self.scroll.add_widget(self.passwords_layout)
        layout.add_widget(self.scroll)
        
        # شريط الأزرار السفلي
        bottom_bar = BoxLayout(size_hint_y=0.1, spacing=dp(5), padding=dp(5))
        
        refresh_btn = Button(
            text='🔄 تحديث',
            background_color=(0.4, 0.45, 0.55, 1)
        )
        refresh_btn.bind(on_press=self.load_passwords)
        bottom_bar.add_widget(refresh_btn)
        
        generate_btn = Button(
            text='✨ توليد',
            background_color=(0.4, 0.45, 0.55, 1)
        )
        generate_btn.bind(on_press=self.show_generator)
        bottom_bar.add_widget(generate_btn)
        
        logout_btn = Button(
            text='🚪 خروج',
            background_color=(0.94, 0.27, 0.27, 1)
        )
        logout_btn.bind(on_press=self.logout)
        bottom_bar.add_widget(logout_btn)
        
        layout.add_widget(bottom_bar)
        
        self.add_widget(layout)
    
    def on_enter(self):
        """عند دخول الشاشة"""
        self.load_passwords()
    
    def load_passwords(self, instance=None):
        """تحميل كلمات المرور"""
        self.passwords_layout.clear_widgets()
        
        app = App.get_running_app()
        passwords = app.storage.get_all_passwords()
        
        if not passwords:
            self.passwords_layout.add_widget(Label(
                text='لا توجد كلمات مرور\nاضغط + للإضافة',
                font_size='18sp',
                size_hint_y=None,
                height=dp(100)
            ))
            return
        
        for idx, pwd in enumerate(passwords):
            card = self.create_password_card(idx, pwd)
            self.passwords_layout.add_widget(card)
    
    def create_password_card(self, index, pwd):
        """إنشاء بطاقة كلمة مرور"""
        card = BoxLayout(
            orientation='vertical',
            size_hint_y=None,
            height=dp(120),
            padding=dp(10)
        )
        
        # خلفية البطاقة
        from kivy.graphics import Color, RoundedRectangle
        with card.canvas.before:
            Color(0.12, 0.16, 0.23, 1)
            card.rect = RoundedRectangle(
                pos=card.pos,
                size=card.size,
                radius=[dp(10)]
            )
        
        card.bind(pos=self.update_rect, size=self.update_rect)
        
        # المحتوى
        content = BoxLayout(orientation='vertical', spacing=dp(5))
        
        # العنوان
        title = Label(
            text=pwd['service'],
            font_size='18sp',
            bold=True,
            size_hint_y=0.4,
            halign='right',
            valign='middle'
        )
        title.bind(size=title.setter('text_size'))
        content.add_widget(title)
        
        # المستخدم
        username = Label(
            text=f"👤 {pwd['username']}",
            font_size='14sp',
            size_hint_y=0.3,
            halign='right',
            valign='middle',
            color=(0.8, 0.84, 0.93, 1)
        )
        username.bind(size=username.setter('text_size'))
        content.add_widget(username)
        
        # الأزرار
        buttons = BoxLayout(size_hint_y=0.3, spacing=dp(5))
        
        view_btn = Button(
            text='👁️ عرض',
            size_hint_x=0.33,
            background_color=(0.39, 0.4, 0.95, 1)
        )
        view_btn.bind(on_press=lambda x: self.view_password(index))
        buttons.add_widget(view_btn)
        
        copy_btn = Button(
            text='� نسخ',
            size_hint_x=0.33,
            background_color=(0.06, 0.73, 0.51, 1)
        )
        copy_btn.bind(on_press=lambda x: self.copy_password(pwd['password']))
        buttons.add_widget(copy_btn)
        
        delete_btn = Button(
            text='🗑️ حذف',
            size_hint_x=0.33,
            background_color=(0.94, 0.27, 0.27, 1)
        )
        delete_btn.bind(on_press=lambda x: self.delete_password(index))
        buttons.add_widget(delete_btn)
        
        content.add_widget(buttons)
        card.add_widget(content)
        
        return card
    
    def update_rect(self, instance, value):
        """تحديث خلفية البطاقة"""
        instance.rect.pos = instance.pos
        instance.rect.size = instance.size
    
    def view_password(self, index):
        """عرض تفاصيل كلمة المرور"""
        app = App.get_running_app()
        pwd = app.storage.get_password(index)
        
        content = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(10))
        
        content.add_widget(Label(
            text=f"الخدمة: {pwd['service']}",
            size_hint_y=0.2
        ))
        content.add_widget(Label(
            text=f"المستخدم: {pwd['username']}",
            size_hint_y=0.2
        ))
        content.add_widget(Label(
            text=f"كلمة المرور: {pwd['password']}",
            size_hint_y=0.2
        ))
        
        if pwd.get('notes'):
            content.add_widget(Label(
                text=f"ملاحظات: {pwd['notes']}",
                size_hint_y=0.2
            ))
        
        close_btn = Button(
            text='إغلاق',
            size_hint_y=0.2,
            background_color=(0.4, 0.45, 0.55, 1)
        )
        
        popup = Popup(
            title='تفاصيل كلمة المرور',
            content=content,
            size_hint=(0.9, 0.6)
        )
        
        close_btn.bind(on_press=popup.dismiss)
        content.add_widget(close_btn)
        
        popup.open()
    
    def copy_password(self, password):
        """نسخ كلمة المرور"""
        Clipboard.copy(password)
        self.show_toast('تم النسخ للحافظة!')
    
    def delete_password(self, index):
        """حذف كلمة مرور"""
        app = App.get_running_app()
        
        content = BoxLayout(orientation='vertical', padding=dp(10), spacing=dp(10))
        content.add_widget(Label(text='هل أنت متأكد من الحذف؟'))
        
        buttons = BoxLayout(spacing=dp(10))
        
        confirm_btn = Button(
            text='نعم',
            background_color=(0.94, 0.27, 0.27, 1)
        )
        cancel_btn = Button(
            text='إلغاء',
            background_color=(0.4, 0.45, 0.55, 1)
        )
        
        popup = Popup(
            title='تأكيد الحذف',
            content=content,
            size_hint=(0.8, 0.3)
        )
        
        def confirm_delete(instance):
            if app.storage.delete_password(index):
                self.show_toast('تم الحذف بنجاح')
                self.load_passwords()
            popup.dismiss()
        
        confirm_btn.bind(on_press=confirm_delete)
        cancel_btn.bind(on_press=popup.dismiss)
        
        buttons.add_widget(cancel_btn)
        buttons.add_widget(confirm_btn)
        content.add_widget(buttons)
        
        popup.open()
    
    def show_add_screen(self, instance):
        """عرض شاشة الإضافة"""
        self.manager.current = 'add'
    
    def show_generator(self, instance):
        """عرض مولد كلمات المرور"""
        self.manager.current = 'generator'
    
    def show_toast(self, message):
        """عرض رسالة قصيرة"""
        popup = Popup(
            title='',
            content=Label(text=message),
            size_hint=(0.6, 0.2),
            auto_dismiss=True
        )
        popup.open()
        from kivy.clock import Clock
        Clock.schedule_once(lambda dt: popup.dismiss(), 1.5)
    
    def logout(self, instance):
        """تسجيل الخروج"""
        self.manager.current = 'login'


class AddScreen(Screen):
    """شاشة إضافة كلمة مرور"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'add'
        
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15))
        
        # العنوان
        header = BoxLayout(size_hint_y=0.1)
        back_btn = Button(
            text='←',
            size_hint_x=0.2,
            font_size='24sp',
            background_color=(0.4, 0.45, 0.55, 1)
        )
        back_btn.bind(on_press=self.go_back)
        header.add_widget(back_btn)
        
        header.add_widget(Label(
            text='إضافة كلمة مرور',
            font_size='20sp',
            bold=True
        ))
        layout.add_widget(header)
        
        # الحقول
        self.service_input = TextInput(
            hint_text='اسم الخدمة (Gmail, Facebook...)',
            multiline=False,
            size_hint_y=0.1,
            font_size='16sp'
        )
        layout.add_widget(self.service_input)
        
        self.username_input = TextInput(
            hint_text='اسم المستخدم / البريد الإلكتروني',
            multiline=False,
            size_hint_y=0.1,
            font_size='16sp'
        )
        layout.add_widget(self.username_input)
        
        # كلمة المرور مع زر التوليد
        pwd_box = BoxLayout(size_hint_y=0.1, spacing=dp(5))
        self.password_input = TextInput(
            hint_text='كلمة المرور',
            password=True,
            multiline=False,
            font_size='16sp'
        )
        pwd_box.add_widget(self.password_input)
        
        generate_btn = Button(
            text='✨',
            size_hint_x=0.2,
            background_color=(0.39, 0.4, 0.95, 1)
        )
        generate_btn.bind(on_press=self.generate_password)
        pwd_box.add_widget(generate_btn)
        layout.add_widget(pwd_box)
        
        self.notes_input = TextInput(
            hint_text='ملاحظات (اختياري)',
            size_hint_y=0.2,
            font_size='16sp'
        )
        layout.add_widget(self.notes_input)
        
        # زر الحفظ
        save_btn = Button(
            text='💾 حفظ',
            size_hint_y=0.1,
            font_size='18sp',
            background_color=(0.06, 0.73, 0.51, 1)
        )
        save_btn.bind(on_press=self.save_password)
        layout.add_widget(save_btn)
        
        # مساحة فارغة
        layout.add_widget(Label(size_hint_y=0.3))
        
        self.add_widget(layout)
    
    def generate_password(self, instance):
        """توليد كلمة مرور"""
        generator = PasswordGenerator()
        password = generator.generate(16, True, True, True)
        self.password_input.text = password
        self.password_input.password = False
    
    def save_password(self, instance):
        """حفظ كلمة المرور"""
        service = self.service_input.text.strip()
        username = self.username_input.text.strip()
        password = self.password_input.text.strip()
        notes = self.notes_input.text.strip()
        
        if not service or not username or not password:
            self.show_popup('خطأ', 'الحقول المطلوبة: الخدمة، المستخدم، كلمة المرور')
            return
        
        app = App.get_running_app()
        if app.storage.add_password(service, username, password, notes):
            self.show_popup('نجح', 'تم حفظ كلمة المرور بنجاح')
            self.clear_fields()
            self.manager.current = 'main'
        else:
            self.show_popup('خطأ', 'فشل حفظ كلمة المرور')
    
    def clear_fields(self):
        """مسح الحقول"""
        self.service_input.text = ''
        self.username_input.text = ''
        self.password_input.text = ''
        self.notes_input.text = ''
        self.password_input.password = True
    
    def go_back(self, instance):
        """العودة للشاشة الرئيسية"""
        self.manager.current = 'main'
    
    def show_popup(self, title, message):
        """عرض رسالة منبثقة"""
        popup = Popup(
            title=title,
            content=Label(text=message),
            size_hint=(0.8, 0.3)
        )
        popup.open()


class GeneratorScreen(Screen):
    """شاشة توليد كلمات المرور"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.name = 'generator'
        self.generator = PasswordGenerator()
        
        layout = BoxLayout(orientation='vertical', padding=dp(20), spacing=dp(15))
        
        # العنوان
        header = BoxLayout(size_hint_y=0.1)
        back_btn = Button(
            text='←',
            size_hint_x=0.2,
            font_size='24sp',
            background_color=(0.4, 0.45, 0.55, 1)
        )
        back_btn.bind(on_press=self.go_back)
        header.add_widget(back_btn)
        
        header.add_widget(Label(
            text='توليد كلمة مرور',
            font_size='20sp',
            bold=True
        ))
        layout.add_widget(header)
        
        # كلمة المرور المولدة
        self.password_label = Label(
            text='',
            font_size='20sp',
            size_hint_y=0.15,
            bold=True,
            color=(0.39, 0.4, 0.95, 1)
        )
        layout.add_widget(self.password_label)
        
        # مؤشر القوة
        self.strength_label = Label(
            text='',
            font_size='16sp',
            size_hint_y=0.1
        )
        layout.add_widget(self.strength_label)
        
        # الأزرار
        buttons = BoxLayout(size_hint_y=0.1, spacing=dp(10))
        
        generate_btn = Button(
            text='✨ توليد جديد',
            background_color=(0.39, 0.4, 0.95, 1)
        )
        generate_btn.bind(on_press=self.generate)
        buttons.add_widget(generate_btn)
        
        copy_btn = Button(
            text='📋 نسخ',
            background_color=(0.06, 0.73, 0.51, 1)
        )
        copy_btn.bind(on_press=self.copy)
        buttons.add_widget(copy_btn)
        
        layout.add_widget(buttons)
        
        # مساحة فارغة
        layout.add_widget(Label(size_hint_y=0.55))
        
        self.add_widget(layout)
    
    def on_enter(self):
        """عند دخول الشاشة"""
        self.generate()
    
    def generate(self, instance=None):
        """توليد كلمة مرور"""
        password = self.generator.generate(16, True, True, True)
        self.password_label.text = password
        
        strength = self.generator.check_strength(password)
        self.strength_label.text = f"القوة: {strength['strength']} ({strength['score']}/7)"
    
    def copy(self, instance):
        """نسخ كلمة المرور"""
        Clipboard.copy(self.password_label.text)
        popup = Popup(
            title='',
            content=Label(text='تم النسخ للحافظة!'),
            size_hint=(0.6, 0.2),
            auto_dismiss=True
        )
        popup.open()
        from kivy.clock import Clock
        Clock.schedule_once(lambda dt: popup.dismiss(), 1.5)
    
    def go_back(self, instance):
        """العودة للشاشة الرئيسية"""
        self.manager.current = 'main'


class PasswordManagerApp(App):
    """التطبيق الرئيسي"""
    
    def build(self):
        """بناء التطبيق"""
        self.title = 'مدير كلمات المرور'
        self.storage = None
        self.master_password = None
        
        # إنشاء مدير الشاشات
        sm = ScreenManager()
        sm.add_widget(LoginScreen())
        sm.add_widget(MainScreen())
        sm.add_widget(AddScreen())
        sm.add_widget(GeneratorScreen())
        
        return sm


if __name__ == '__main__':
    PasswordManagerApp().run()
