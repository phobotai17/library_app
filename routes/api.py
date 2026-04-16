from flask import Blueprint, jsonify, request
from models import Book
# Khởi tạo Blueprint cho API
api_bp = Blueprint("api", __name__)

# Tạm thời,tự "serialize" (chuyển đổi) object thành dict
def serialize_book(book):
    return {
        "id": book.id,
        "title": book.title,
        "author": book.author,
        "genre": book.genre,
        "total_copies": book.total_copies,
        "available_copies": book.available_copies
    }

@api_bp.route("/books")
def get_books():
    # Lấy tham số 'q' từ URL (ví dụ: /api/books?q=Python)
    q = request.args.get("q", "").strip()
    
    query = Book.query
    if q:
        query = query.filter(Book.title.ilike(f"%{q}%"))
        
    books = query.order_by(Book.title.asc()).all()
    
    # Chuyển danh sách object Book thành danh sách dict
    book_list = [serialize_book(book) for book in books]
    
    return jsonify(books=book_list)

@api_bp.route("/book/<int:book_id>")
def get_book_detail(book_id):
    book = Book.query.get_or_404(book_id)
    return jsonify(book=serialize_book(book))