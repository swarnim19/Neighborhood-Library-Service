import requests

BASE = 'http://localhost:8000'


def create_member(name, email):
    r = requests.post(f'{BASE}/members', json={'name': name, 'email': email})
    return r.json()


def create_book(title, author=None):
    r = requests.post(f'{BASE}/books', json={'title': title, 'author': author})
    return r.json()


def add_copy(book_id, barcode):
    r = requests.post(f'{BASE}/books/{book_id}/copies', json={'barcode': barcode})
    return r.json()


def borrow(member_id, copy_id):
    r = requests.post(f'{BASE}/loans', json={'member_id': member_id, 'book_copy_id': copy_id})
    return r.status_code, r.json()


def ret(loan_id):
    r = requests.post(f'{BASE}/loans/{loan_id}/return')
    return r.json()


if __name__ == '__main__':
    m = create_member('Bob', 'bob@example.com')
    b = create_book('Example Book', 'Author')
    copy = add_copy(b['id'], 'BC-100')
    status, loan = borrow(m['id'], copy['id'])
    print('borrow', status, loan)
