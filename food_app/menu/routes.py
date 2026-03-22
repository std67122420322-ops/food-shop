from flask import Blueprint, render_template, request, flash, redirect, url_for
from food_app.extensions import db
from food_app.models import Food, Category
from flask_login import login_required, current_user

menu_bp = Blueprint('menu', __name__, template_folder='templates')

@menu_bp.route('/')
@login_required
def index():
    foods = db.session.scalars(
        db.select(Food).where(Food.user == current_user)
    ).all()
    return render_template('menu/index.html', title='เมนูของฉัน', foods=foods)

@menu_bp.route('/new', methods=['GET', 'POST'])
@login_required
def new_food():
    categories = db.session.scalars(db.select(Category)).all()
    if request.method == 'POST':
        name = request.form.get('name')
        price = request.form.get('price')
        description = request.form.get('description')
        img_url = request.form.get('img_url')
        cat_ids = request.form.getlist('categories')
        is_available = request.form.get('is_available') == 'on'

        if db.session.scalar(db.select(Food).where(Food.name == name)):
            flash(f'เมนู "{name}" มีอยู่แล้ว!', 'warning')
            return redirect(url_for('menu.new_food'))

        selected_cats = [db.session.get(Category, int(cid)) for cid in cat_ids]
        food = Food(
            name=name,
            price=float(price),
            description=description,
            img_url=img_url,
            is_available=is_available,
            user_id=current_user.id,
            categories=selected_cats
        )
        db.session.add(food)
        db.session.commit()
        flash('เพิ่มเมนูอาหารสำเร็จ!', 'success')
        return redirect(url_for('menu.index'))

    return render_template('menu/new_food.html', title='เพิ่มเมนูใหม่', categories=categories)

@menu_bp.route('/<int:id>/edit', methods=['GET', 'POST'])
@login_required
def edit_food(id):
    food = db.session.get(Food, id)
    categories = db.session.scalars(db.select(Category)).all()
    if request.method == 'POST':
        food.name = request.form.get('name')
        food.price = float(request.form.get('price'))
        food.description = request.form.get('description')
        food.img_url = request.form.get('img_url')
        food.is_available = request.form.get('is_available') == 'on'
        cat_ids = request.form.getlist('categories')
        food.categories = [db.session.get(Category, int(cid)) for cid in cat_ids]
        db.session.commit()
        flash('แก้ไขเมนูสำเร็จ!', 'success')
        return redirect(url_for('menu.index'))
    return render_template('menu/edit_food.html', title='แก้ไขเมนู', food=food, categories=categories)

@menu_bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete_food(id):
    food = db.session.get(Food, id)
    db.session.delete(food)
    db.session.commit()
    flash('ลบเมนูสำเร็จ!', 'success')
    return redirect(url_for('menu.index'))
