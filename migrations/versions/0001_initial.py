"""initial

Revision ID: 0001
Revises: 
Create Date: 2026-04-15
"""
from alembic import op
import sqlalchemy as sa

revision = '0001'
down_revision = None
branch_labels = None
depends_on = None


def upgrade():
    op.create_table(
        'members',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('name', sa.String(length=128), nullable=False),
        sa.Column('email', sa.String(length=128), nullable=False),
        sa.Column('phone', sa.String(length=32)),
        sa.Column('created_at', sa.DateTime(), nullable=True),
    )
    op.create_table(
        'books',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('title', sa.String(length=256), nullable=False),
        sa.Column('author', sa.String(length=256)),
        sa.Column('isbn', sa.String(length=32)),
        sa.Column('publisher', sa.String(length=128)),
        sa.Column('year', sa.Integer),
        sa.Column('created_at', sa.DateTime(), nullable=True),
    )
    op.create_table(
        'book_copies',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('book_id', sa.Integer, sa.ForeignKey('books.id'), nullable=False),
        sa.Column('barcode', sa.String(length=64)),
        sa.Column('status', sa.String(length=32)),
        sa.Column('added_at', sa.DateTime(), nullable=True),
    )
    op.create_table(
        'loans',
        sa.Column('id', sa.Integer, primary_key=True),
        sa.Column('book_copy_id', sa.Integer, sa.ForeignKey('book_copies.id'), nullable=False),
        sa.Column('member_id', sa.Integer, sa.ForeignKey('members.id'), nullable=False),
        sa.Column('borrowed_at', sa.DateTime(), nullable=True),
        sa.Column('due_at', sa.DateTime(), nullable=True),
        sa.Column('returned_at', sa.DateTime(), nullable=True),
        sa.Column('status', sa.String(length=32)),
    )


def downgrade():
    op.drop_table('loans')
    op.drop_table('book_copies')
    op.drop_table('books')
    op.drop_table('members')
