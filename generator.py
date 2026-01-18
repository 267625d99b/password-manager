"""
وحدة توليد كلمات المرور القوية
"""
import secrets
import string


class PasswordGenerator:
    """مولد كلمات مرور عشوائية قوية"""
    
    @staticmethod
    def generate(length: int = 16, use_symbols: bool = True, 
                 use_numbers: bool = True, use_uppercase: bool = True) -> str:
        """
        توليد كلمة مرور عشوائية
        :param length: طول كلمة المرور
        :param use_symbols: استخدام رموز خاصة
        :param use_numbers: استخدام أرقام
        :param use_uppercase: استخدام أحرف كبيرة
        :return: كلمة المرور المولدة
        """
        characters = string.ascii_lowercase
        
        if use_uppercase:
            characters += string.ascii_uppercase
        if use_numbers:
            characters += string.digits
        if use_symbols:
            characters += string.punctuation
        
        # توليد كلمة مرور عشوائية آمنة
        password = ''.join(secrets.choice(characters) for _ in range(length))
        
        return password
    
    @staticmethod
    def check_strength(password: str) -> dict:
        """
        فحص قوة كلمة المرور
        :param password: كلمة المرور
        :return: معلومات عن قوة كلمة المرور
        """
        length = len(password)
        has_lower = any(c.islower() for c in password)
        has_upper = any(c.isupper() for c in password)
        has_digit = any(c.isdigit() for c in password)
        has_symbol = any(c in string.punctuation for c in password)
        
        score = 0
        if length >= 8:
            score += 1
        if length >= 12:
            score += 1
        if length >= 16:
            score += 1
        if has_lower:
            score += 1
        if has_upper:
            score += 1
        if has_digit:
            score += 1
        if has_symbol:
            score += 1
        
        strength = "ضعيفة جداً"
        if score >= 6:
            strength = "قوية جداً"
        elif score >= 4:
            strength = "قوية"
        elif score >= 3:
            strength = "متوسطة"
        elif score >= 2:
            strength = "ضعيفة"
        
        return {
            "score": score,
            "max_score": 7,
            "strength": strength,
            "length": length,
            "has_lowercase": has_lower,
            "has_uppercase": has_upper,
            "has_numbers": has_digit,
            "has_symbols": has_symbol
        }
