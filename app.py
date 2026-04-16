from routes.api import api_bp
from flask import Flask, render_template, request
from config import Config
from extensions import db, login_manager, mail
from models import User
from routes.auth import auth_bp
from routes.admin import admin_bp
from routes.books import books_bp
from routes.borrow import borrow_bp
from routes.reservations import reservations_bp

def create_app():
    
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Khởi tạo các extension
    db.init_app(app)
    login_manager.init_app(app)
    mail.init_app(app)

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    # Đăng ký blueprint
    app.register_blueprint(auth_bp)
    app.register_blueprint(api_bp, url_prefix="/api")
    app.register_blueprint(admin_bp, url_prefix="/admin")
    app.register_blueprint(books_bp, url_prefix="/books")
    app.register_blueprint(borrow_bp, url_prefix="/borrow")
    app.register_blueprint(reservations_bp, url_prefix="/reservations")

    @app.route("/")
    def index():
        return render_template("index.html")

    # Tạo bảng và chèn admin trong app context
    with app.app_context():
        db.create_all()
        
    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
