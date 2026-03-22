from flask import Blueprint, render_template, request, abort
from food_app.extensions import db
from food_app.models import Food, Category

core_bp = Blueprint('core', __name__)

@core_bp.route('/')
def index():
    page = request.args.get('page', default=1, type=int)
    category_id = request.args.get('category', type=int)
    search = request.args.get('q', default='', type=str)

    query = db.select(Food).where(Food.is_available == True)

    if category_id:
        query = query.join(Food.categories).where(Category.id == category_id)
    if search:
        query = query.where(Food.name.ilike(f'%{search}%'))

    foods = db.paginate(query, per_page=8, page=page)
    categories = db.session.scalars(db.select(Category)).all()

    return render_template('core/index.html', 
                           foods=foods, 
                           categories=categories, 
                           selected_category=category_id, 
                           search=search)

@core_bp.route('/food/<int:id>')
def detail(id):
    food = db.session.get(Food, id)
    if not food:
        abort(404)
    return render_template('core/food_detail.html', food=food)