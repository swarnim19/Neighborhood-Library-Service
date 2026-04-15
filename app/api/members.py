from flask import Blueprint, request, jsonify
from ..schemas import MemberSchema
from ..extensions import db
from ..models import Member

bp = Blueprint('members', __name__)

member_schema = MemberSchema()
members_schema = MemberSchema(many=True)


@bp.route('', methods=['POST'])
def create_member():
    payload = request.get_json() or {}
    errors = member_schema.validate(payload)
    if errors:
        return jsonify({'errors': errors}), 400
    member = Member(**payload)
    db.session.add(member)
    db.session.commit()
    return member_schema.jsonify(member), 201


@bp.route('', methods=['GET'])
def list_members():
    m = Member.query.limit(100).all()
    return members_schema.jsonify(m)


@bp.route('/<int:member_id>', methods=['GET'])
def get_member(member_id: int):
    member = Member.query.get_or_404(member_id)
    return member_schema.jsonify(member)


@bp.route('/<int:member_id>', methods=['PUT'])
def update_member(member_id: int):
    member = Member.query.get_or_404(member_id)
    payload = request.get_json() or {}
    errors = member_schema.validate(payload, partial=True)
    if errors:
        return jsonify({'errors': errors}), 400
    for k, v in payload.items():
        setattr(member, k, v)
    db.session.commit()
    return member_schema.jsonify(member)


@bp.route('/<int:member_id>', methods=['DELETE'])
def delete_member(member_id: int):
    member = Member.query.get_or_404(member_id)
    db.session.delete(member)
    db.session.commit()
    return '', 204
