import os
from flask import Blueprint, render_template, request, redirect, url_for, flash, current_app
from food_app.extensions import db, bcrypt
from food_app.models import User
from flask_login import login_user, logout_user, current_user, login_required
from werkzeug.utils import secure_filename

users_bp = Blueprint('users', __name__, template_folder='templates')

def save_avatar(form_picture):
    f_name, f_ext = os.path.splitext(form_picture.filename)
    picture_fn = secure_filename(f_name) + f_ext
    picture_path = os.path.join(current_app.root_path, 'static', 'profile_pics', picture_fn)
    
    os.makedirs(os.path.dirname(picture_path), exist_ok=True)
    form_picture.save(picture_path)
    return picture_fn

@users_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')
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

@users_bp.route('/profile', methods=['GET', 'POST'])
@login_required
def profile():
    if request.method == 'POST':
        if request.files.get('avatar_file'):
            avatar_fn = save_avatar(request.files['avatar_file'])
            current_user.avatar = avatar_fn
        
        current_user.firstname = request.form.get('firstname')
        current_user.lastname = request.form.get('lastname')
        current_user.email = request.form.get('email')
        
        db.session.commit()
        flash('อัปเดตโปรไฟล์สำเร็จ!', 'success')
        return redirect(url_for('users.profile'))
        
    image_file = url_for('static', filename='profile_pics/' + (current_user.avatar or 'avatar.png'))
    return render_template('users/profile.html', title='โปรไฟล์', image_file=image_file)

@users_bp.route('/change_password', methods=['GET', 'POST'])
@login_required
def change_password():
    if request.method == 'POST':
        old_pwd = request.form.get('old_password')
        new_pwd = request.form.get('new_password')
        if bcrypt.check_password_hash(current_user.password, old_pwd):
            current_user.password = bcrypt.generate_password_hash(new_pwd).decode('utf-8')
            db.session.commit()
            flash('เปลี่ยนรหัสผ่านสำเร็จ!', 'success')
            return redirect(url_for('users.profile'))
        flash('รหัสผ่านเดิมไม่ถูกต้อง', 'danger')
    return render_template('users/change_password.html', title='เปลี่ยนรหัสผ่าน')