#!/usr/bin/env python3
"""
إنشاء أيقونات التطبيق
"""
from PIL import Image, ImageDraw, ImageFont
import os

def create_icon(size, filename):
    """إنشاء أيقونة بحجم محدد"""
    # إنشاء صورة بخلفية زرقاء
    img = Image.new('RGB', (size, size), color='#6366f1')
    draw = ImageDraw.Draw(img)
    
    # رسم قفل بسيط
    lock_color = '#ffffff'
    
    # جسم القفل
    lock_width = size // 2
    lock_height = size // 3
    lock_x = (size - lock_width) // 2
    lock_y = size // 2
    
    draw.rounded_rectangle(
        [lock_x, lock_y, lock_x + lock_width, lock_y + lock_height],
        radius=size // 20,
        fill=lock_color
    )
    
    # قوس القفل
    arc_width = lock_width // 2
    arc_height = lock_height // 2
    arc_x = (size - arc_width) // 2
    arc_y = lock_y - arc_height
    
    draw.arc(
        [arc_x, arc_y, arc_x + arc_width, arc_y + arc_height * 2],
        start=180,
        end=0,
        fill=lock_color,
        width=size // 20
    )
    
    # حفظ الصورة
    img.save(filename, 'PNG')
    print(f'✅ تم إنشاء: {filename}')

def main():
    """إنشاء جميع الأيقونات"""
    static_dir = 'static'
    
    if not os.path.exists(static_dir):
        os.makedirs(static_dir)
    
    print('🎨 جاري إنشاء الأيقونات...\n')
    
    # إنشاء أيقونات بأحجام مختلفة
    create_icon(192, os.path.join(static_dir, 'icon-192.png'))
    create_icon(512, os.path.join(static_dir, 'icon-512.png'))
    
    print('\n✅ تم إنشاء جميع الأيقونات بنجاح!')

if __name__ == '__main__':
    try:
        main()
    except ImportError:
        print('⚠️  المكتبة Pillow غير مثبتة')
        print('لتثبيتها: pip install Pillow')
        print('\nأو يمكنك استخدام أيقونات جاهزة من الإنترنت')
