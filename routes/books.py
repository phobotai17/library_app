from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_required, current_user
from extensions import db
from models import Book, Role
from forms import BookForm
from routes.admin import roles_required

books_bp = Blueprint("books", __name__, template_folder="../templates")


@books_bp.route("/", methods=["GET"])
@login_required
def list_books():
    q = request.args.get("q", "").strip()
    genre = request.args.get("genre", "").strip()
    author = request.args.get("author", "").strip()

    query = Book.query
    if q:
        query = query.filter(Book.title.ilike(f"%{q}%"))
    if genre:
        query = query.filter(Book.genre.ilike(f"%{genre}%"))
    if author:
        query = query.filter(Book.author.ilike(f"%{author}%"))

    books = query.order_by(Book.created_at.desc()).all()
    return render_template("books/list.html", books=books, q=q, genre=genre, author=author)

@books_bp.route("/<int:book_id>")
@login_required
def book_detail(book_id):
    book = Book.query.get_or_404(book_id)
    return render_template("books/detail.html", book=book)

@books_bp.route("/new", methods=["GET", "POST"])
@login_required
@roles_required([Role.ADMIN, Role.LIBRARIAN]) 
def book_new():
    
    form = BookForm()
    if form.validate_on_submit():
        book = Book(
            title=form.title.data,
            author=form.author.data,
            genre=form.genre.data,
            isbn=form.isbn.data or None,
            total_copies=form.total_copies.data,
            available_copies=form.total_copies.data,
        )
        db.session.add(book)
        db.session.commit()
        flash("Đã thêm sách.", "success")
        return redirect(url_for("books.list_books"))
    return render_template("books/form.html", form=form)

@books_bp.route("/<int:book_id>/edit", methods=["GET", "POST"])
@login_required
@roles_required([Role.ADMIN, Role.LIBRARIAN]) 
def book_edit(book_id):
    
    book = Book.query.get_or_404(book_id)
    form = BookForm(obj=book)
    if form.validate_on_submit():
        book.title = form.title.data
        book.author = form.author.data
        book.genre = form.genre.data
        book.isbn = form.isbn.data or None
        # cập nhật tổng số bản và điều chỉnh available tương ứng
        diff = form.total_copies.data - book.total_copies
        book.total_copies = form.total_copies.data
        book.available_copies = max(0, book.available_copies + diff)
        db.session.commit()
        flash("Đã cập nhật sách.", "success")
        return redirect(url_for("books.list_books"))
    return render_template("books/form.html", form=form, book=book)

@books_bp.route("/<int:book_id>/delete", methods=["POST"])
@login_required
@roles_required([Role.ADMIN, Role.LIBRARIAN]) 
def book_delete(book_id):
    
    book = Book.query.get_or_404(book_id)
    try:
        db.session.delete(book)
        db.session.commit()
        flash("Đã xóa sách.", "success")
    except Exception as e:
        db.session.rollback()
        flash(f"Lỗi khi xóa sách: {e}", "danger")

    return redirect(url_for("books.list_books"))