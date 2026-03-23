from flask import Blueprint, render_template, request
from food_app.models import Food, Category
from food_app.extensions import db

core_bp = Blueprint('core', __name__, template_folder='templates')

@core_bp.route('/')
def index():
    page = request.args.get('page', 1, type=int)
    search = request.args.get('q', '')
    category_id = request.args.get('category', type=int)

    
    query = db.select(Food)    
    if search:
        query = query.where(Food.name.icontains(search))
    
    if category_id:
        query = query.join(Food.categories).where(Category.id == category_id)
    query = query.order_by(Food.created_at.desc())
    foods = db.paginate(query, page=page, per_page=8, error_out=False)
    categories = db.session.scalars(db.select(Category)).all()
    
    return render_template('core/index.html', 
                           foods=foods, 
                           search=search, 
                           selected_category=category_id,
                           categories=categories)

@core_bp.route('/food/<int:id>')
def detail(id):
    food = db.get_or_404(Food, id)
    return render_template('core/detail.html', food=food)