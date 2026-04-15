from flask import Blueprint, request, jsonify
from ..extensions import db
from ..models import Member

bp = Blueprint('auth', __name__)


@bp.route('/login', methods=['POST'])
def login():
    # minimal/demo: allow login by email only (no password) for staff demo
    data = request.get_json() or {}
    email = data.get('email')
    if not email:
        return jsonify({'error': 'email_required'}), 400
    member = Member.query.filter_by(email=email).first()
    if not member:
        return jsonify({'error': 'invalid_credentials'}), 401
    # return simple token (in prod use JWT)
    return jsonify({'token': f'demo-token:{member.id}'})
