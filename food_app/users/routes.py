from flask import Blueprint, render_template, request, redirect, url_for, flash
from food_app.extensions import db, bcrypt
from food_app.models import User
from flask_login import login_user, logout_user, current_user, login_required

# เปลี่ยนชื่อเป็น users_bp
users_bp = Blueprint('users', __name__, template_folder='templates')

@users_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
        confirm_password = request.form.get('confirm_password')

        if password != confirm_password:
            flash('รหัสผ่านไม่ตรงกัน!', 'danger')
            return redirect(url_for('users.register'))

        pwd_hash = bcrypt.generate_password_hash(password).decode('utf-8')
        user = User(username=username, email=email, password=pwd_hash)
        db.session.add(user)
        db.session.commit()
        flash('สมัครสมาชิกสำเร็จ!', 'success')
        return redirect(url_for('users.login'))
    return render_template('users/register.html', title='สมัครสมาชิก')

@users_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = db.session.scalar(db.select(User).where(User.username == username))
        if user and bcrypt.check_password_hash(user.password, password):
            login_user(user)
            return redirect(url_for('core.index'))
        flash('ชื่อผู้ใช้หรือรหัสผ่านไม่ถูกต้อง', 'danger')
    return render_template('users/login.html', title='เข้าสู่ระบบ')

@users_bp.route('/logout')
def logout():
    logout_user()
    return redirect(url_for('core.index'))