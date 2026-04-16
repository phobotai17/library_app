from sqlalchemy import func
from models import Book, BorrowRecord, BorrowStatus, User

def top_borrowed_books(limit=5):
    # sách mượn nhiều nhất theo số lượng phiếu đã trả hoặc đang mượn
    return (
        Book.query
        .join(BorrowRecord, BorrowRecord.book_id == Book.id)
        .filter(BorrowRecord.status.in_([BorrowStatus.BORROWED, BorrowStatus.RETURNED, BorrowStatus.OVERDUE]))
        .with_entities(Book, func.count(BorrowRecord.id).label("borrow_count"))
        .group_by(Book.id)
        .order_by(func.count(BorrowRecord.id).desc())
        .limit(limit)
        .all()
    )

def most_active_readers(limit=5):
    return (
        User.query
        .join(BorrowRecord, BorrowRecord.user_id == User.id)
        .with_entities(User, func.count(BorrowRecord.id).label("borrow_count"))
        .group_by(User.id)
        .order_by(func.count(BorrowRecord.id).desc())
        .limit(limit)
        .all()
    )

def overdue_books():
    return BorrowRecord.query.filter(BorrowRecord.status == BorrowStatus.OVERDUE).all()
