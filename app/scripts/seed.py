from app.extensions import db
from app.models import Book, Member, BookCopy


def run():
    # simple seed
    b1 = Book(title='The Great Gatsby', author='F. Scott Fitzgerald', isbn='9780743273565')
    m1 = Member(name='Alice', email='alice@example.com')
    db.session.add_all([b1, m1])
    db.session.commit()
    copy = BookCopy(book_id=b1.id, barcode='BC-0001')
    db.session.add(copy)
    db.session.commit()
    print('Seeded sample data')


if __name__ == '__main__':
    run()
