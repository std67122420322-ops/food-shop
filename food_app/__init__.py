from flask import Flask
from food_app.extensions import db, bcrypt, login_manager

def create_app():
    app = Flask(__name__)

    # --- Config ---
    app.config['SECRET_KEY'] = 'dev-secret-key-12345'
    # External URL จาก Render
    app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://mini_project_6uzg_user:ud7fySIepbfjlSf5bmr74UCzE1azQ3TT@dpg-d6l4rihaae7s73fvkm40-a.oregon-postgres.render.com/mini_project_6uzg'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # --- Init ---
    db.init_app(app)
    bcrypt.init_app(app)
    login_manager.init_app(app)

    # --- Login Manager Config ---
    login_manager.login_view = 'users.login' # ชี้ไปที่ Blueprint users
    login_manager.login_message_category = 'info'

    from food_app.models import User
    @login_manager.user_loader
    def load_user(user_id):
        return db.session.get(User, int(user_id))

    # --- Register Blueprints ---
    from food_app.core.routes import core_bp
    from food_app.users.routes import users_bp
    
    app.register_blueprint(core_bp)
    app.register_blueprint(users_bp) # สำคัญ: ต้องใช้ชื่อ users_bp ให้ตรงกับใน routes.py

    with app.app_context():
        db.create_all()

    return app