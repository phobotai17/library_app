from datetime import datetime
from enum import Enum
from extensions import db
from flask_login import UserMixin

class Role(Enum):
    ADMIN = "admin"
    LIBRARIAN = "librarian" # Quyền quản lý sách
    USER = "user"

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    name = db.Column(db.String(120), nullable=False)
    role = db.Column(db.Enum(Role), default=Role.USER, nullable=False)
    is_active = db.Column(db.Boolean, default=True)

    borrows = db.relationship("BorrowRecord", backref="user", lazy=True)
    reservations = db.relationship("Reservation", backref="user", lazy=True)

class Book(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False, index=True)
    author = db.Column(db.String(150), nullable=False, index=True)
    genre = db.Column(db.String(100), index=True)
    isbn = db.Column(db.String(20), unique=True, nullable=True)
    total_copies = db.Column(db.Integer, default=1, nullable=False)
    available_copies = db.Column(db.Integer, default=1, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    borrows = db.relationship("BorrowRecord", backref="book", lazy=True, cascade="all, delete-orphan")
    reservations = db.relationship("Reservation", backref="book", lazy=True, cascade="all, delete-orphan")

class BorrowStatus(Enum):
    BORROWED = "borrowed"
    RETURNED = "returned"
    OVERDUE = "overdue"

class BorrowRecord(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey("book.id"), nullable=False)
    borrowed_at = db.Column(db.DateTime, default=datetime.utcnow)
    due_at = db.Column(db.DateTime, nullable=False)
    returned_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.Enum(BorrowStatus), default=BorrowStatus.BORROWED, nullable=False)
    penalty = db.Column(db.Integer, default=0)  # số tiền phạt (đơn vị tuỳ ý)

class ReservationStatus(Enum):
    PENDING = "pending"
    NOTIFIED = "notified"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

class Reservation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("user.id"), nullable=False)
    book_id = db.Column(db.Integer, db.ForeignKey("book.id"), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    status = db.Column(db.Enum(ReservationStatus), default=ReservationStatus.PENDING, nullable=False)