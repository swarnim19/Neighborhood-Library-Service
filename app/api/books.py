from flask import Blueprint, request, jsonify
from ..schemas import BookSchema, BookCopySchema
from ..extensions import db, es_client
from ..models import Book, BookCopy

bp = Blueprint('books', __name__)

book_schema = BookSchema()
books_schema = BookSchema(many=True)
copy_schema = BookCopySchema()


@bp.route('', methods=['POST'])
def create_book():
    payload = request.get_json() or {}
    errors = book_schema.validate(payload)
    if errors:
        return jsonify({'errors': errors}), 400
    book = Book(**payload)
    db.session.add(book)
    db.session.commit()
    return book_schema.jsonify(book), 201


@bp.route('', methods=['GET'])
def list_books():
    q = request.args.get('q')
    if q and es_client.client:
        res = es_client.client.search(index='books', q=q)
        ids = [int(hit['_id']) for hit in res['hits']['hits']]
        books = Book.query.filter(Book.id.in_(ids)).all()
    else:
        books = Book.query.limit(100).all()
    return books_schema.jsonify(books)


@bp.route('/<int:book_id>', methods=['GET'])
def get_book(book_id: int):
    book = Book.query.get_or_404(book_id)
    return book_schema.jsonify(book)


@bp.route('/<int:book_id>/copies', methods=['POST'])
def add_copy(book_id: int):
    data = request.get_json() or {}
    data['book_id'] = book_id
    errors = copy_schema.validate(data)
    if errors:
        return jsonify({'errors': errors}), 400
    Book.query.get_or_404(book_id)
    copy = BookCopy(**data)
    db.session.add(copy)
    db.session.commit()
    return copy_schema.jsonify(copy), 201


@bp.route('/<int:book_id>/copies', methods=['GET'])
def list_copies(book_id: int):
    Book.query.get_or_404(book_id)
    copies = BookCopy.query.filter_by(book_id=book_id).all()
    return BookCopySchema(many=True).jsonify(copies)
