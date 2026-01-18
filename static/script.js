// ========== Global Variables ==========
let allPasswords = [];
let currentPasswordIndex = null;
let currentViewPassword = null;

// ========== Initialize ==========
document.addEventListener('DOMContentLoaded', () => {
    loadPasswords();
    
    // Password strength checker
    const passwordInput = document.getElementById('password');
    if (passwordInput) {
        passwordInput.addEventListener('input', () => {
            checkPasswordStrength(passwordInput.value);
        });
    }
});

// ========== Load Passwords ==========
async function loadPasswords() {
    try {
        const response = await fetch('/api/passwords');
        const data = await response.json();
        
        if (response.ok) {
            allPasswords = data.passwords;
            displayPasswords(allPasswords);
        } else {
            showError('فشل تحميل كلمات المرور');
        }
    } catch (error) {
        showError('خطأ في الاتصال بالخادم');
    }
}

// ========== Display Passwords ==========
function displayPasswords(passwords) {
    const grid = document.getElementById('passwordsGrid');
    const emptyState = document.getElementById('emptyState');
    const countElement = document.getElementById('passwordCount');
    
    if (passwords.length === 0) {
        grid.style.display = 'none';
        emptyState.style.display = 'block';
        countElement.textContent = '0 كلمة مرور';
        return;
    }
    
    grid.style.display = 'grid';
    emptyState.style.display = 'none';
    countElement.textContent = `${passwords.length} كلمة مرور`;
    
    grid.innerHTML = passwords.map((pwd, index) => `
        <div class="password-card" onclick="viewPassword(${index})">
            <div class="password-card-header">
                <div>
                    <div class="password-card-title">${escapeHtml(pwd.service)}</div>
                    <div class="password-card-username">${escapeHtml(pwd.username)}</div>
                </div>
                <div class="password-card-icon">${pwd.service.charAt(0).toUpperCase()}</div>
            </div>
            ${pwd.notes ? `<div class="password-card-footer">📝 ${escapeHtml(pwd.notes.substring(0, 50))}${pwd.notes.length > 50 ? '...' : ''}</div>` : ''}
        </div>
    `).join('');
}

// ========== Search Passwords ==========
function searchPasswords() {
    const query = document.getElementById('searchInput').value.toLowerCase();
    
    if (!query) {
        displayPasswords(allPasswords);
        return;
    }
    
    const filtered = allPasswords.filter(pwd => 
        pwd.service.toLowerCase().includes(query) ||
        pwd.username.toLowerCase().includes(query) ||
        (pwd.notes && pwd.notes.toLowerCase().includes(query))
    );
    
    displayPasswords(filtered);
}

// ========== Show Add Modal ==========
function showAddModal() {
    currentPasswordIndex = null;
    document.getElementById('modalTitle').textContent = 'إضافة كلمة مرور جديدة';
    document.getElementById('passwordForm').reset();
    document.getElementById('passwordIndex').value = '';
    document.getElementById('strengthIndicator').style.display = 'none';
    document.getElementById('passwordModal').classList.add('active');
}

// ========== Show Edit Modal ==========
function showEditModal(index) {
    currentPasswordIndex = index;
    const pwd = allPasswords[index];
    
    document.getElementById('modalTitle').textContent = 'تعديل كلمة المرور';
    document.getElementById('passwordIndex').value = index;
    document.getElementById('service').value = pwd.service;
    document.getElementById('username').value = pwd.username;
    document.getElementById('password').value = pwd.password;
    document.getElementById('notes').value = pwd.notes || '';
    
    checkPasswordStrength(pwd.password);
    
    document.getElementById('passwordModal').classList.add('active');
}

// ========== Close Modal ==========
function closeModal() {
    document.getElementById('passwordModal').classList.remove('active');
}

// ========== Submit Password Form ==========
document.getElementById('passwordForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const index = document.getElementById('passwordIndex').value;
    const data = {
        service: document.getElementById('service').value,
        username: document.getElementById('username').value,
        password: document.getElementById('password').value,
        notes: document.getElementById('notes').value
    };
    
    try {
        let response;
        if (index === '') {
            // Add new
            response = await fetch('/api/passwords', {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
        } else {
            // Update existing
            response = await fetch(`/api/passwords/${index}`, {
                method: 'PUT',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify(data)
            });
        }
        
        const result = await response.json();
        
        if (response.ok) {
            closeModal();
            loadPasswords();
            showSuccess(result.message);
        } else {
            showError(result.error);
        }
    } catch (error) {
        showError('خطأ في الاتصال بالخادم');
    }
});

// ========== View Password ==========
function viewPassword(index) {
    currentPasswordIndex = index;
    const pwd = allPasswords[index];
    currentViewPassword = pwd.password;
    
    document.getElementById('viewService').textContent = pwd.service;
    document.getElementById('viewUsername').textContent = pwd.username;
    document.getElementById('viewPassword').textContent = '••••••••••••';
    document.getElementById('viewPassword').classList.add('password-hidden');
    
    if (pwd.notes) {
        document.getElementById('viewNotes').textContent = pwd.notes;
        document.getElementById('viewNotesField').style.display = 'block';
    } else {
        document.getElementById('viewNotesField').style.display = 'none';
    }
    
    document.getElementById('viewModal').classList.add('active');
}

// ========== Close View Modal ==========
function closeViewModal() {
    document.getElementById('viewModal').classList.remove('active');
    currentViewPassword = null;
}

// ========== Toggle View Password ==========
function toggleViewPassword() {
    const element = document.getElementById('viewPassword');
    
    if (element.classList.contains('password-hidden')) {
        element.textContent = currentViewPassword;
        element.classList.remove('password-hidden');
    } else {
        element.textContent = '••••••••••••';
        element.classList.add('password-hidden');
    }
}

// ========== Edit Password ==========
function editPassword() {
    closeViewModal();
    showEditModal(currentPasswordIndex);
}

// ========== Confirm Delete ==========
function confirmDelete() {
    if (confirm('هل أنت متأكد من حذف كلمة المرور هذه؟')) {
        deletePassword(currentPasswordIndex);
    }
}

// ========== Delete Password ==========
async function deletePassword(index) {
    try {
        const response = await fetch(`/api/passwords/${index}`, {
            method: 'DELETE'
        });
        
        const result = await response.json();
        
        if (response.ok) {
            closeViewModal();
            loadPasswords();
            showSuccess(result.message);
        } else {
            showError(result.error);
        }
    } catch (error) {
        showError('خطأ في الاتصال بالخادم');
    }
}

// ========== Generator Modal ==========
function showGeneratorModal() {
    document.getElementById('generatorModal').classList.add('active');
    generateNewPassword();
}

function closeGeneratorModal() {
    document.getElementById('generatorModal').classList.remove('active');
}

async function generateNewPassword() {
    const length = document.getElementById('genLength').value;
    const useUppercase = document.getElementById('genUppercase').checked;
    const useNumbers = document.getElementById('genNumbers').checked;
    const useSymbols = document.getElementById('genSymbols').checked;
    
    try {
        const response = await fetch('/api/generate-password', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                length: parseInt(length),
                use_uppercase: useUppercase,
                use_numbers: useNumbers,
                use_symbols: useSymbols
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            document.getElementById('generatedPassword').value = data.password;
            updateGeneratorStrength(data.strength);
        }
    } catch (error) {
        showError('خطأ في توليد كلمة المرور');
    }
}

function updateLength(value) {
    document.getElementById('lengthValue').textContent = value;
    generateNewPassword();
}

function updateGeneratorStrength(strength) {
    const bar = document.getElementById('genStrengthBar');
    const text = document.getElementById('genStrengthText');
    
    const percentage = (strength.score / strength.max_score) * 100;
    bar.style.width = percentage + '%';
    
    let color;
    if (strength.score >= 6) color = '#10b981';
    else if (strength.score >= 4) color = '#3b82f6';
    else if (strength.score >= 3) color = '#f59e0b';
    else color = '#ef4444';
    
    bar.style.background = color;
    text.textContent = `${strength.strength} (${strength.score}/${strength.max_score})`;
    text.style.color = color;
}

function copyGeneratedPassword() {
    const password = document.getElementById('generatedPassword').value;
    copyToClipboard(password);
}

// ========== Password Strength Checker ==========
async function checkPasswordStrength(password) {
    if (!password) {
        document.getElementById('strengthIndicator').style.display = 'none';
        return;
    }
    
    try {
        const response = await fetch('/api/check-strength', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ password })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            const indicator = document.getElementById('strengthIndicator');
            const bar = document.getElementById('strengthBar');
            const text = document.getElementById('strengthText');
            
            indicator.style.display = 'block';
            
            const percentage = (data.strength.score / data.strength.max_score) * 100;
            bar.style.width = percentage + '%';
            
            let color;
            if (data.strength.score >= 6) color = '#10b981';
            else if (data.strength.score >= 4) color = '#3b82f6';
            else if (data.strength.score >= 3) color = '#f59e0b';
            else color = '#ef4444';
            
            bar.style.background = color;
            text.textContent = `${data.strength.strength} (${data.strength.score}/${data.strength.max_score})`;
            text.style.color = color;
        }
    } catch (error) {
        console.error('Error checking strength:', error);
    }
}

// ========== Toggle Password Field ==========
function togglePasswordField() {
    const input = document.getElementById('password');
    input.type = input.type === 'password' ? 'text' : 'password';
}

// ========== Generate Password in Modal ==========
async function generatePasswordInModal() {
    try {
        const response = await fetch('/api/generate-password', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
                length: 16,
                use_uppercase: true,
                use_numbers: true,
                use_symbols: true
            })
        });
        
        const data = await response.json();
        
        if (response.ok) {
            document.getElementById('password').value = data.password;
            checkPasswordStrength(data.password);
        }
    } catch (error) {
        showError('خطأ في توليد كلمة المرور');
    }
}

// ========== Copy Text ==========
function copyText(elementId) {
    const element = document.getElementById(elementId);
    let text = element.textContent;
    
    // If it's the password field and hidden, use the actual password
    if (elementId === 'viewPassword' && element.classList.contains('password-hidden')) {
        text = currentViewPassword;
    }
    
    copyToClipboard(text);
}

function copyToClipboard(text) {
    navigator.clipboard.writeText(text).then(() => {
        showSuccess('تم النسخ للحافظة!');
    }).catch(() => {
        showError('فشل النسخ');
    });
}

// ========== Logout ==========
async function logout() {
    if (confirm('هل أنت متأكد من تسجيل الخروج؟')) {
        try {
            await fetch('/api/logout', { method: 'POST' });
            window.location.href = '/';
        } catch (error) {
            window.location.href = '/';
        }
    }
}

// ========== Notifications ==========
function showSuccess(message) {
    showNotification(message, 'success');
}

function showError(message) {
    showNotification(message, 'error');
}

function showNotification(message, type) {
    // Create notification element
    const notification = document.createElement('div');
    notification.className = `notification notification-${type}`;
    notification.textContent = message;
    notification.style.cssText = `
        position: fixed;
        top: 20px;
        right: 20px;
        padding: 16px 24px;
        background: ${type === 'success' ? '#10b981' : '#ef4444'};
        color: white;
        border-radius: 8px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
        z-index: 10000;
        animation: slideIn 0.3s ease;
    `;
    
    document.body.appendChild(notification);
    
    setTimeout(() => {
        notification.style.animation = 'slideOut 0.3s ease';
        setTimeout(() => notification.remove(), 300);
    }, 3000);
}

// ========== Utility Functions ==========
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

// ========== Animations ==========
const style = document.createElement('style');
style.textContent = `
    @keyframes slideIn {
        from {
            transform: translateX(100%);
            opacity: 0;
        }
        to {
            transform: translateX(0);
            opacity: 1;
        }
    }
    
    @keyframes slideOut {
        from {
            transform: translateX(0);
            opacity: 1;
        }
        to {
            transform: translateX(100%);
            opacity: 0;
        }
    }
`;
document.head.appendChild(style);
