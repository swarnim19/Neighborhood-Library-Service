from marshmallow import Schema, fields, validate


class MemberSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1))
    email = fields.Email(required=True)
    phone = fields.Str()


class BookSchema(Schema):
    id = fields.Int(dump_only=True)
    title = fields.Str(required=True)
    author = fields.Str()
    isbn = fields.Str()
    publisher = fields.Str()
    year = fields.Int()


class BookCopySchema(Schema):
    id = fields.Int(dump_only=True)
    book_id = fields.Int(required=True)
    barcode = fields.Str()
    status = fields.Str()


class LoanSchema(Schema):
    id = fields.Int(dump_only=True)
    book_copy_id = fields.Int(required=True)
    member_id = fields.Int(required=True)
    borrowed_at = fields.DateTime(dump_only=True)
    due_at = fields.DateTime()
    returned_at = fields.DateTime(dump_only=True)
    status = fields.Str()
