from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from extensions import db, mail
from models import BorrowRecord, Book, BorrowStatus
from services.borrowing_service import borrow_book, return_book, mark_overdue_and_compute_penalties
from services.reservation_service import fulfill_reservation_if_available
from flask_mail import Message

borrow_bp = Blueprint("borrow", __name__, template_folder="../templates")

@borrow_bp.route("/")
@login_required
def list_borrow():
    records = BorrowRecord.query.filter_by(user_id=current_user.id).order_by(BorrowRecord.borrowed_at.desc()).all()
    return render_template("borrow/list.html", records=records)

@borrow_bp.route("/borrow/<int:book_id>", methods=["POST"])
@login_required
def borrow_action(book_id):
    record, err = borrow_book(current_user, book_id)
    if err:
        flash(err, "warning")
    else:
        flash("Đã mượn sách thành công.", "success")
    return redirect(url_for("books.book_detail", book_id=book_id))

@borrow_bp.route("/return/<int:record_id>", methods=["POST"])
@login_required
def return_action(record_id):
    record = BorrowRecord.query.get_or_404(record_id)
    if record.user_id != current_user.id:
        from flask import abort
        abort(403)
    record, err = return_book(record_id)
    if err:
        flash(err, "warning")
    else:
        # xử lý đặt trước
        reservation = fulfill_reservation_if_available(record.book)
        if reservation:
            # gửi email thông báo
            if reservation.user.email:
                msg = Message(
                    subject="Sách bạn đặt đã sẵn sàng",
                    recipients=[reservation.user.email],
                    body=f"Sách '{record.book.title}' đã sẵn sàng. Vui lòng đến mượn trong 24h."
                )
                mail.send(msg)
        flash(f"Đã trả sách. Tiền phạt: {record.penalty}.", "success")
    return redirect(url_for("borrow.list_borrow"))

@borrow_bp.route("/overdue/refresh", methods=["POST"])
@login_required
def refresh_overdue():
    # chỉ admin mới chạy thao tác batch này
    if current_user.role.name != "ADMIN":
        from flask import abort
        abort(403)
    count = mark_overdue_and_compute_penalties()
    flash(f"Đã cập nhật quá hạn cho {count} phiếu mượn.", "info")
    return redirect(url_for("admin.dashboard"))

@borrow_bp.route("/<int:record_id>")
@login_required
def borrow_detail(record_id):
    record = BorrowRecord.query.get_or_404(record_id)
    if record.user_id != current_user.id:
        from flask import abort
        abort(403)
    return render_template("borrow/detail.html", record=record)
