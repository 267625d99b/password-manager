#!/usr/bin/env python3
"""
تطبيق ويب لمدير كلمات المرور
Password Manager Web Application
"""
from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_session import Session
from functools import wraps
import secrets
import os
from storage import PasswordStorage
from generator import PasswordGenerator

app = Flask(__name__)
app.config['SECRET_KEY'] = secrets.token_hex(32)
app.config['SESSION_TYPE'] = 'filesystem'
app.config['SESSION_PERMANENT'] = False
Session(app)

# مولد كلمات المرور
generator = PasswordGenerator()


def login_required(f):
    """ديكوريتر للتحقق من تسجيل الدخول"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'authenticated' not in session or not session['authenticated']:
            return jsonify({'error': 'غير مصرح - يجب تسجيل الدخول'}), 401
        return f(*args, **kwargs)
    return decorated_function


def get_storage():
    """الحصول على مدير التخزين من الجلسة"""
    if 'storage_id' not in session:
        return None
    
    storage = PasswordStorage()
    if storage.initialize(session.get('master_password', '')):
        return storage
    return None


@app.route('/')
def index():
    """الصفحة الرئيسية"""
    if session.get('authenticated'):
        return redirect(url_for('dashboard'))
    return render_template('login.html')


@app.route('/api/login', methods=['POST'])
def login():
    """تسجيل الدخول"""
    data = request.get_json()
    master_password = data.get('master_password', '')
    
    if not master_password:
        return jsonify({'error': 'كلمة المرور مطلوبة'}), 400
    
    # محاولة تهيئة التخزين
    storage = PasswordStorage()
    if storage.initialize(master_password):
        session['authenticated'] = True
        session['master_password'] = master_password
        session['storage_id'] = secrets.token_hex(16)
        return jsonify({'success': True, 'message': 'تم تسجيل الدخول بنجاح'})
    else:
        return jsonify({'error': 'كلمة المرور الرئيسية خاطئة'}), 401


@app.route('/api/logout', methods=['POST'])
def logout():
    """تسجيل الخروج"""
    session.clear()
    return jsonify({'success': True, 'message': 'تم تسجيل الخروج'})


@app.route('/dashboard')
@login_required
def dashboard():
    """لوحة التحكم"""
    return render_template('dashboard.html')


@app.route('/api/passwords', methods=['GET'])
@login_required
def get_passwords():
    """الحصول على جميع كلمات المرور"""
    storage = get_storage()
    if not storage:
        return jsonify({'error': 'فشل الوصول للبيانات'}), 500
    
    passwords = storage.get_all_passwords()
    return jsonify({'passwords': passwords})


@app.route('/api/passwords/search', methods=['POST'])
@login_required
def search_passwords():
    """البحث عن كلمات مرور"""
    data = request.get_json()
    query = data.get('query', '')
    
    storage = get_storage()
    if not storage:
        return jsonify({'error': 'فشل الوصول للبيانات'}), 500
    
    results = storage.search_passwords(query)
    return jsonify({'results': results})


@app.route('/api/passwords', methods=['POST'])
@login_required
def add_password():
    """إضافة كلمة مرور جديدة"""
    data = request.get_json()
    
    service = data.get('service', '').strip()
    username = data.get('username', '').strip()
    password = data.get('password', '').strip()
    notes = data.get('notes', '').strip()
    
    if not service or not username or not password:
        return jsonify({'error': 'الحقول المطلوبة: الخدمة، المستخدم، كلمة المرور'}), 400
    
    storage = get_storage()
    if not storage:
        return jsonify({'error': 'فشل الوصول للبيانات'}), 500
    
    if storage.add_password(service, username, password, notes):
        return jsonify({'success': True, 'message': 'تم إضافة كلمة المرور بنجاح'})
    else:
        return jsonify({'error': 'فشل إضافة كلمة المرور'}), 500


@app.route('/api/passwords/<int:index>', methods=['PUT'])
@login_required
def update_password(index):
    """تحديث كلمة مرور"""
    data = request.get_json()
    
    storage = get_storage()
    if not storage:
        return jsonify({'error': 'فشل الوصول للبيانات'}), 500
    
    service = data.get('service')
    username = data.get('username')
    password = data.get('password')
    notes = data.get('notes')
    
    if storage.update_password(index, service, username, password, notes):
        return jsonify({'success': True, 'message': 'تم التحديث بنجاح'})
    else:
        return jsonify({'error': 'فشل التحديث'}), 500


@app.route('/api/passwords/<int:index>', methods=['DELETE'])
@login_required
def delete_password(index):
    """حذف كلمة مرور"""
    storage = get_storage()
    if not storage:
        return jsonify({'error': 'فشل الوصول للبيانات'}), 500
    
    if storage.delete_password(index):
        return jsonify({'success': True, 'message': 'تم الحذف بنجاح'})
    else:
        return jsonify({'error': 'فشل الحذف'}), 500


@app.route('/api/generate-password', methods=['POST'])
@login_required
def generate_password():
    """توليد كلمة مرور"""
    data = request.get_json()
    
    length = int(data.get('length', 16))
    use_symbols = data.get('use_symbols', True)
    use_numbers = data.get('use_numbers', True)
    use_uppercase = data.get('use_uppercase', True)
    
    password = generator.generate(length, use_symbols, use_numbers, use_uppercase)
    strength = generator.check_strength(password)
    
    return jsonify({
        'password': password,
        'strength': strength
    })


@app.route('/api/check-strength', methods=['POST'])
@login_required
def check_strength():
    """فحص قوة كلمة مرور"""
    data = request.get_json()
    password = data.get('password', '')
    
    if not password:
        return jsonify({'error': 'كلمة المرور مطلوبة'}), 400
    
    strength = generator.check_strength(password)
    return jsonify({'strength': strength})


if __name__ == '__main__':
    # إنشاء مجلد القوالب إذا لم يكن موجوداً
    os.makedirs('templates', exist_ok=True)
    os.makedirs('static', exist_ok=True)
    
    print("=" * 60)
    print("🔐 مدير كلمات المرور - تطبيق ويب")
    print("=" * 60)
    print("\n🌐 التطبيق يعمل على: http://localhost:5000")
    print("\n⚠️  للإيقاف: اضغط Ctrl+C\n")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
