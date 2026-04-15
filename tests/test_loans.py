import pytest
from app.models import Member, Book, BookCopy, Loan


def test_borrow_and_return(tmp_path, monkeypatch):
    # Use an in-memory SQLite DB for fast tests
    from app import create_app
    from app.extensions import db

    app = create_app()
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'
    with app.app_context():
        db.create_all()
        m = Member(name='T', email='t@example.com')
        b = Book(title='B')
        db.session.add_all([m, b])
        db.session.commit()
        c = BookCopy(book_id=b.id, barcode='BC1')
        db.session.add(c)
        db.session.commit()

        # create loan
        loan = Loan(book_copy_id=c.id, member_id=m.id, status='borrowed')
        c.status = 'on_loan'
        db.session.add(loan)
        db.session.commit()
        assert loan.id is not None
        assert c.status == 'on_loan'

        # return
        loan.returned_at = loan.borrowed_at
        loan.status = 'returned'
        c.status = 'available'
        db.session.commit()
        assert loan.status == 'returned'
