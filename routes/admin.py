from flask import Blueprint, render_template
from flask_login import login_required, current_user
from models import Role
from functools import wraps
from flask import abort
from flask import render_template, Response
from weasyprint import HTML
from datetime import datetime
from services.stats_service import top_borrowed_books, most_active_readers, overdue_books

admin_bp = Blueprint("admin", __name__, template_folder="../templates")

def admin_required(func):
    from functools import wraps
    @wraps(func)
    def wrapper(*args, **kwargs):
        if not current_user.is_authenticated or current_user.role != Role.ADMIN:
            from flask import abort
            abort(403)
        return func(*args, **kwargs)
    return wrapper

def roles_required(roles_list):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if not current_user.is_authenticated:
                abort(401) # Chưa đăng nhập
                
            print(f"--- DEBUG: Đang kiểm tra quyền ---")
            print(f"Người dùng: {current_user.email}")
            print(f"Quyền của họ là: {current_user.role}")
                
            if current_user.role not in roles_list:
                abort(403) # Không có quyền
            return func(*args, **kwargs)
        return wrapper
    return decorator

@admin_bp.route("/dashboard")
@login_required
@admin_required
def dashboard():
    top_books = top_borrowed_books()
    active_readers = most_active_readers()
    overdue = overdue_books()
    return render_template("dashboard.html", top_books=top_books, active_readers=active_readers, overdue=overdue)


@admin_bp.route("/report/overdue.pdf")
@login_required
@admin_required # Chỉ Admin mới được xem
def report_overdue_pdf():
    # 1. Lấy dữ liệu
    overdue_records = overdue_books() # Dùng service bạn đã viết

    # 2. Render template HTML thành 1 chuỗi (string)
    today_str = datetime.utcnow().strftime('%d-%m-%Y')
    html_string = render_template(
        "reports/overdue_report.html",
        records=overdue_records,
        today_date=today_str
    )

    # 3. Dùng WeasyPrint để chuyển HTML string thành PDF
    pdf_file = HTML(string=html_string).write_pdf()

    # 4. Trả về file PDF cho trình duyệt
    return Response(
        pdf_file,
        mimetype="application/pdf",
        headers={
            "Content-Disposition": "attachment;filename=bao_cao_qua_han.pdf"
        }
    )