from flask_login import login_required, current_user
from flask import Blueprint, render_template, make_response
from weasyprint import HTML
from models import Book, BorrowRecord, Reservation

report_bp = Blueprint("report", __name__, url_prefix="/report")

# Xuất danh sách sách
@report_bp.route("/books")
def export_books_pdf():
    books = Book.query.all()
    html = render_template("report/books_pdf.html", books=books)
    pdf = HTML(string=html).write_pdf()

    response = make_response(pdf)
    response.headers["Content-Type"] = "application/pdf"
    response.headers["Content-Disposition"] = "attachment; filename=books_report.pdf"
    return response

# Xuất phiếu mượn của user hiện tại
@report_bp.route("/my-borrowed")
@login_required
def export_my_borrowed_pdf():
    records = BorrowRecord.query.filter_by(user_id=current_user.id).all()
    html = render_template("report/my_borrowed_pdf.html", records=records, user=current_user)
    pdf = HTML(string=html).write_pdf()

    response = make_response(pdf)
    response.headers["Content-Type"] = "application/pdf"
    response.headers["Content-Disposition"] = "inline; filename=my_borrowed_report.pdf"
    return response

# Xuất danh sách đặt trước của user hiện tại
@report_bp.route("/my-reservations")
@login_required
def export_my_reservations_pdf():
    reservations = Reservation.query.filter_by(user_id=current_user.id).all()
    html = render_template("report/my_reservations_pdf.html", reservations=reservations, user=current_user)
    pdf = HTML(string=html).write_pdf()

    response = make_response(pdf)
    response.headers["Content-Type"] = "application/pdf"
    response.headers["Content-Disposition"] = "inline; filename=my_reservations_report.pdf"
    return response
