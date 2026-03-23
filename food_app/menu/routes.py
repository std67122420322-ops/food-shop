from flask import Blueprint, render_template, redirect, url_for, request, flash
from flask_login import login_required, current_user
from food_app.models import Food, Category
from food_app.extensions import db

menu_bp = Blueprint('menu', __name__, template_folder='templates')

@menu_bp.route('/my-menu')
@login_required
def index():
    foods = current_user.foods 
    return render_template('menu/my_menu.html', foods=foods)

@menu_bp.route('/add', methods=['GET', 'POST'])
@login_required
def add_food():
    if request.method == 'POST':
        try:
            new_food = Food(
                name=request.form.get('name'),
                price=float(request.form.get('price')),
                description=request.form.get('description'),
                img_url=request.form.get('img_url'),
                is_available=True if request.form.get('is_available') == 'on' else False,
                user_id=current_user.id
            )
            category_ids = request.form.getlist('categories')
            if category_ids:
                selected_cats = db.session.scalars(db.select(Category).where(Category.id.in_(category_ids))).all()
                new_food.categories.extend(selected_cats)

            db.session.add(new_food)
            db.session.commit()
            flash(f'เพิ่มเมนู "{new_food.name}" สำเร็จ!', 'success')
            return redirect(url_for('menu.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'ผิดพลาด: {str(e)}', 'danger')

    categories = db.session.scalars(db.select(Category)).all()
    return render_template('menu/add_food.html', categories=categories)

@menu_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
@login_required
def edit_food(id):
    food = db.get_or_404(Food, id)
    if food.user != current_user:
        flash('ไม่มีสิทธิ์แก้ไข', 'danger')
        return redirect(url_for('menu.index'))
    
    if request.method == 'POST':
        food.name = request.form.get('name')
        food.price = float(request.form.get('price'))
        food.description = request.form.get('description')
        food.img_url = request.form.get('img_url')
        food.is_available = True if request.form.get('is_available') == 'on' else False
        
        category_ids = request.form.getlist('categories')
        food.categories = db.session.scalars(db.select(Category).where(Category.id.in_(category_ids))).all()

        db.session.commit()
        flash('อัปเดตสำเร็จ!', 'success')
        return redirect(url_for('menu.index'))
    
    categories = db.session.scalars(db.select(Category)).all()
    return render_template('menu/edit_food.html', food=food, categories=categories)

@menu_bp.route('/delete/<int:id>', methods=['POST'])
@login_required
def delete_food(id):
    food = db.get_or_404(Food, id)
    if food.user == current_user:
        db.session.delete(food)
        db.session.commit()
        flash('ลบเรียบร้อย', 'info')
    return redirect(url_for('menu.index'))