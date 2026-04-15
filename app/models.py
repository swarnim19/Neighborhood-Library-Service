from datetime import datetime
from enum import Enum
from .extensions import db


class LoanStatus(Enum):
    BORROWED = 'borrowed'
    RETURNED = 'returned'


class Member(db.Model):
    __tablename__ = 'members'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(128), nullable=False)
    email = db.Column(db.String(128), unique=True, nullable=False)
    phone = db.Column(db.String(32))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class Book(db.Model):
    __tablename__ = 'books'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(256), nullable=False)
    author = db.Column(db.String(256))
    isbn = db.Column(db.String(32), index=True)
    publisher = db.Column(db.String(128))
    year = db.Column(db.Integer)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


class BookCopy(db.Model):
    __tablename__ = 'book_copies'
    id = db.Column(db.Integer, primary_key=True)
    book_id = db.Column(db.Integer, db.ForeignKey('books.id'), nullable=False)
    barcode = db.Column(db.String(64), unique=True)
    status = db.Column(db.String(32), default='available', index=True)
    added_at = db.Column(db.DateTime, default=datetime.utcnow)
    book = db.relationship('Book', backref=db.backref('copies', lazy='dynamic'))


class Loan(db.Model):
    __tablename__ = 'loans'
    id = db.Column(db.Integer, primary_key=True)
    book_copy_id = db.Column(db.Integer, db.ForeignKey('book_copies.id'), nullable=False)
    member_id = db.Column(db.Integer, db.ForeignKey('members.id'), nullable=False)
    borrowed_at = db.Column(db.DateTime, default=datetime.utcnow)
    due_at = db.Column(db.DateTime, nullable=True)
    returned_at = db.Column(db.DateTime, nullable=True)
    status = db.Column(db.String(32), default=LoanStatus.BORROWED.value)
    copy = db.relationship('BookCopy')
    member = db.relationship('Member')
