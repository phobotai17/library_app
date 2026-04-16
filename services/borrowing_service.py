from datetime import datetime
from extensions import db
from models import Book, BorrowRecord, BorrowStatus
from utils import compute_due_date, compute_penalty

def borrow_book(user, book_id):
    book = Book.query.get_or_404(book_id)
    if book.available_copies <= 0:
        return None, "Sách hiện không còn bản để mượn."

    record = BorrowRecord(
        user_id=user.id,
        book_id=book.id,
        due_at=compute_due_date(),
        status=BorrowStatus.BORROWED,
    )
    book.available_copies -= 1
    db.session.add(record)
    db.session.commit()
    return record, None

def return_book(record_id):
    record = BorrowRecord.query.get_or_404(record_id)
    if record.status == BorrowStatus.RETURNED:
        return record, "Phiếu mượn đã được trả trước đó."

    record.returned_at = datetime.utcnow()
    record.penalty = compute_penalty(record.due_at, record.returned_at)
    record.status = BorrowStatus.RETURNED
    record.book.available_copies += 1
    db.session.commit()
    return record, None

def mark_overdue_and_compute_penalties(now=None):
    now = now or datetime.utcnow()
    updated = 0
    for r in BorrowRecord.query.filter(BorrowRecord.status == BorrowStatus.BORROWED).all():
        if now > r.due_at:
            r.status = BorrowStatus.OVERDUE
            r.penalty = compute_penalty(r.due_at, now)
            updated += 1
    db.session.commit()
    return updated
