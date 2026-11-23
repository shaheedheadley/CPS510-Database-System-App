# import sqlalchemy as sa

# user_book_m2m = db.Table(
#     "user_book",
#     sa.Column("user_id", sa.ForeignKey(User.id), primary_key=True),
#     sa.Column("book_id", sa.ForeignKey(Book.id), primary_key=True),
# )

from typing import Optional
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship

# Defines model base class
class Base(DeclarativeBase):
    pass

# Creates the database object with Base class
db = SQLAlchemy(model_class=Base)

# Defines Branch class reflective of database branch table/attributes
class Branch(db.Model):
    __tablename__ = "branch"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    address: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True)
    phone: Mapped[Optional[str]] = mapped_column(String(12))