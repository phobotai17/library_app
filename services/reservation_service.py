from extensions import db
from models import Book, Reservation, ReservationStatus

def create_reservation(user, book_id):
    book = Book.query.get_or_404(book_id)
    # Chỉ cho đặt nếu không còn bản sẵn sàng
    if book.available_copies > 0:
        return None, "Sách còn bản sẵn sàng, bạn có thể mượn ngay."

    res = Reservation(user_id=user.id, book_id=book.id)
    db.session.add(res)
    db.session.commit()
    return res, None

def fulfill_reservation_if_available(book):
    # Khi một bản sách được trả, nếu có người đặt thì thông báo và giữ chỗ
    res = Reservation.query.filter_by(book_id=book.id, status=ReservationStatus.PENDING)\
                           .order_by(Reservation.created_at.asc()).first()
    if res:
        res.status = ReservationStatus.NOTIFIED
        db.session.commit()
        return res
    return None
