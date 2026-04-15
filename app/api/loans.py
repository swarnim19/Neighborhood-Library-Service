from flask import Blueprint, request, jsonify
from ..schemas import LoanSchema
from ..extensions import db, redis_client
from ..models import Loan, BookCopy, Member
from datetime import datetime

bp = Blueprint('loans', __name__)

loan_schema = LoanSchema()
loans_schema = LoanSchema(many=True)


def _acquire_lock(key: str, timeout: int = 5):
    # very small helper using redis SETNX pattern
    client = redis_client.client
    if not client:
        return True
    return client.set(name=key, value='1', nx=True, ex=timeout)


def _release_lock(key: str):
    client = redis_client.client
    if client:
        client.delete(key)


@bp.route('', methods=['POST'])
def create_loan():
    payload = request.get_json() or {}
    errors = loan_schema.validate(payload)
    if errors:
        return jsonify({'errors': errors}), 400

    copy_id = payload['book_copy_id']
    member_id = payload['member_id']

    copy = BookCopy.query.get(copy_id)
    if not copy:
        return jsonify({'error': 'copy_not_found'}), 404
    if copy.status != 'available':
        return jsonify({'error': 'copy_not_available'}), 409

    # optimistic lock with redis key per copy
    lock_key = f'lock:copy:{copy_id}'
    got = _acquire_lock(lock_key)
    if not got:
        return jsonify({'error': 'resource_locked'}), 409

    try:
        # double-check inside transaction
        copy = BookCopy.query.with_for_update().get(copy_id)
        if copy.status != 'available':
            return jsonify({'error': 'copy_not_available'}), 409
        member = Member.query.get(member_id)
        if not member:
            return jsonify({'error': 'member_not_found'}), 404

        loan = Loan(book_copy_id=copy_id, member_id=member_id, borrowed_at=datetime.utcnow(), status='borrowed')
        copy.status = 'on_loan'
        db.session.add(loan)
        db.session.commit()
        return loan_schema.jsonify(loan), 201
    finally:
        _release_lock(lock_key)


@bp.route('/<int:loan_id>/return', methods=['POST'])
def return_loan(loan_id: int):
    loan = Loan.query.get_or_404(loan_id)
    if loan.status == 'returned':
        return jsonify({'error': 'already_returned'}), 400
    copy = BookCopy.query.get(loan.book_copy_id)
    loan.returned_at = datetime.utcnow()
    loan.status = 'returned'
    if copy:
        copy.status = 'available'
    db.session.commit()
    return loan_schema.jsonify(loan)


@bp.route('', methods=['GET'])
def list_loans():
    member_id = request.args.get('member_id')
    q = Loan.query
    if member_id:
        q = q.filter_by(member_id=int(member_id))
    loans = q.limit(100).all()
    return loans_schema.jsonify(loans)
