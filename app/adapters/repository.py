from typing import Optional
from ..extensions import db
from ..models import Member, Book, BookCopy, Loan


class Repository:
    @staticmethod
    def add(obj):
        db.session.add(obj)
        db.session.commit()
        return obj

    @staticmethod
    def get_member(member_id: int) -> Optional[Member]:
        return Member.query.get(member_id)

    @staticmethod
    def get_copy(copy_id: int) -> Optional[BookCopy]:
        return BookCopy.query.get(copy_id)
