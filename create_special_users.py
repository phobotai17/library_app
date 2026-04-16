import os
from app import create_app
from extensions import db
from models import User, Role
from werkzeug.security import generate_password_hash
# Tạo tài khoản ADMIN
admin_email = "khoi.2374802010242@vanlanguni.vn"
admin_pass = "pass1234"
# Tạo tài khoản LIBRARIAN
lib_email = "khoidoan1147@gmail.com"
lib_pass = "pass123"

app = create_app()

with app.app_context():
    # Kiểm tra Admin
    if not User.query.filter_by(email=admin_email).first():
        admin_user = User(
            name="Admin User",
            email=admin_email,
            password_hash=generate_password_hash(admin_pass),
            role=Role.ADMIN # <-- Phân quyền ADMIN
        )
        db.session.add(admin_user)
        print(f"Đã tạo tài khoản ADMIN: {admin_email}")
    else:
        print(f"Tài khoản ADMIN {admin_email} đã tồn tại.")

    # Kiểm tra Librarian
    if not User.query.filter_by(email=lib_email).first():
        lib_user = User(
            name="Librarian User",
            email=lib_email,
            password_hash=generate_password_hash(lib_pass),
            role=Role.LIBRARIAN # <-- Phân quyền LIBRARIAN
        )
        db.session.add(lib_user)
        print(f"Đã tạo tài khoản LIBRARIAN: {lib_email}")
    else:
        print(f"Tài khoản LIBRARIAN {lib_email} đã tồn tại.")

    db.session.commit()
    print("Hoàn tất!")