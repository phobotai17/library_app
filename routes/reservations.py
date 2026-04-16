from flask import Blueprint, render_template, redirect, url_for, flash
from flask_login import login_required, current_user
from models import Reservation
from services.reservation_service import create_reservation

reservations_bp = Blueprint("reservations", __name__, template_folder="../templates")

@reservations_bp.route("/")
@login_required
def list_reservations():
    items = Reservation.query.filter_by(user_id=current_user.id).order_by(Reservation.created_at.desc()).all()
    return render_template("reservations/list.html", reservations=items)

@reservations_bp.route("/create/<int:book_id>", methods=["POST"])
@login_required
def create(book_id):
    res, err = create_reservation(current_user, book_id)
    if err:
        flash(err, "warning")
    else:
        flash("Đã đặt trước sách.", "success")
    return redirect(url_for("books.book_detail", book_id=book_id))

@reservations_bp.route("/<int:reservation_id>")
@login_required
def reservation_detail(reservation_id):
    res = Reservation.query.get_or_404(reservation_id)
    if res.user_id != current_user.id:
        from flask import abort
        abort(403)
    return render_template("reservations/detail.html", reservation=res)
