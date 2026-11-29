# import sqlalchemy as sa

# user_book_m2m = db.Table(
#     "user_book",
#     sa.Column("user_id", sa.ForeignKey(User.id), primary_key=True),
#     sa.Column("book_id", sa.ForeignKey(Book.id), primary_key=True),
# )

from datetime import date
from typing import Optional
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import CheckConstraint, ForeignKey, Integer, String, UniqueConstraint, func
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

    lib_user = relationship("Lib_user", cascade="save-update, merge", backref="branch")
    book_copy = relationship("Book_copy", cascade="all, delete-orphan", backref="branch")

class Lib_user(db.Model):
    __tablename__ = "lib_user"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50))
    last_name: Mapped[str] = mapped_column(String(50))
    email: Mapped[str] = mapped_column(String(50), unique=True)
    password: Mapped[str] = mapped_column(String(100))
    phone: Mapped[Optional[str]] = mapped_column(String(12))
    reg_date: Mapped[date] = mapped_column(server_default=func.now())
    branch_id: Mapped[Optional[int]] = mapped_column(ForeignKey("branch.id"))

    member = relationship("Member", cascade="all, delete-orphan", backref="lib_user")
    staff = relationship("Staff", cascade="all, delete-orphan", backref="lib_user")

class Staff(db.Model):
    __tablename__ = "staff"

    account_id: Mapped[int] = mapped_column(ForeignKey("lib_user.id"), primary_key=True)

class Member(db.Model):
    __tablename__ = "member"

    account_id: Mapped[int] = mapped_column(ForeignKey("lib_user.id"), primary_key=True)

    rating = relationship("Rating", cascade="all, delete-orphan", backref="member")
    reading_list = relationship("Reading_list", cascade="all, delete-orphan", backref="member")
    hold = relationship("Hold", cascade="all, delete-orphan", backref="member")
    loan = relationship("Loan", cascade="all, delete-orphan", backref="member")

class Publisher(db.Model):
    __tablename__ = "publisher"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    email: Mapped[Optional[str]] = mapped_column(String(50))
    phone: Mapped[Optional[str]] = mapped_column(String(12))

    publisher_works = relationship("Publisher_works", cascade="all, delete-orphan", backref="publisher")

class Author(db.Model):
    __tablename__ = "author"

    id: Mapped[int] = mapped_column(primary_key=True)
    first_name: Mapped[str] = mapped_column(String(50))
    last_name: Mapped[str] = mapped_column(String(50))

    author_works = relationship("Author_works", cascade="all, delete-orphan", backref="author")

class Book(db.Model):
    __tablename__ = "book"

    id: Mapped[int] = mapped_column(primary_key=True)
    isbn: Mapped[str] = mapped_column(String(20), unique=True)
    title: Mapped[str] = mapped_column(String(200))
    genre: Mapped[Optional[str]] = mapped_column(String(20))
    pub_year: Mapped[Optional[int]] = mapped_column(Integer)
    edition: Mapped[Optional[str]] = mapped_column(String(20))
    language: Mapped[Optional[str]] = mapped_column(String(30))

    rating = relationship("Rating", cascade="all, delete-orphan", backref="book")
    reading_list = relationship("Reading_list", cascade="all, delete-orphan", backref="book")
    hold = relationship("Hold", cascade="all, delete-orphan", backref="book")
    book_copy = relationship("Book_copy", cascade="all, delete-orphan", backref="book")
    publisher_works = relationship("Publisher_works", cascade="all, delete-orphan", backref="book")
    author_works = relationship("Author_works", cascade="all, delete-orphan", backref="book")

    __table_args__ = (
        CheckConstraint(pub_year >= 1, name='ck_book_year_min'),
        CheckConstraint(pub_year <= 9999, name='ck_book_year_max'),
    )

class Author_works(db.Model):
    __tablename__ = "author_works"

    author_id: Mapped[int] = mapped_column(ForeignKey("author.id"), primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("book.id"), primary_key=True)

class Publisher_works(db.Model):
    __tablename__ = "publisher_works"

    publisher_id: Mapped[int] = mapped_column(ForeignKey("publisher.id"), primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("book.id"), primary_key=True)

class Book_copy(db.Model):
    __tablename__ = "book_copy"

    id: Mapped[int] = mapped_column(primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("book.id"))
    branch_id: Mapped[int] = mapped_column(ForeignKey("branch.id"))
    condition: Mapped[str] = mapped_column(String(4))
    status: Mapped[str] = mapped_column(String(9))

    loan = relationship("Loan", cascade="all, delete-orphan", backref="book_copy")

    __table_args__ = (
        CheckConstraint("condition IN ('NEW', 'GOOD', 'FAIR', 'POOR')", name="ck_copy_condition"),
        CheckConstraint("status IN ('AVAILABLE', 'BORROWED', 'ON HOLD')", name="ck_copy_status"),
    )
    
class Loan(db.Model):
    __tablename__ = "loan"

    id: Mapped[int] = mapped_column(primary_key=True)
    member_id: Mapped[int] = mapped_column(Integer, ForeignKey("member.account_id"))
    copy_id: Mapped[int] = mapped_column(Integer, ForeignKey("book_copy.id"))
    loan_date: Mapped[date] = mapped_column(server_default=func.now())
    due_date: Mapped[date] = mapped_column(server_default=func.now())
    return_date: Mapped[Optional[date]] = mapped_column(server_default=func.now())

class Hold(db.Model):
    __tablename__ = "hold"

    id: Mapped[int] = mapped_column(primary_key=True)
    member_id: Mapped[int] = mapped_column(Integer, ForeignKey("member.account_id"))
    book_id: Mapped[int] = mapped_column(Integer, ForeignKey("book.id"))
    hold_date: Mapped[date] = mapped_column(server_default=func.now())

class Reading_list(db.Model):
    __tablename__ = "reading_list"

    id: Mapped[int] = mapped_column(primary_key=True)
    member_id: Mapped[int] = mapped_column(Integer, ForeignKey("member.account_id"))
    book_id: Mapped[int] = mapped_column(Integer, ForeignKey("book.id"))
    add_date: Mapped[date] = mapped_column(server_default=func.now())

    __table_args__ = (
      UniqueConstraint("member_id", "book_id", name="uq_reading_list_entry"),
    )

class Rating(db.Model):
    __tablename__ = "rating"

    id: Mapped[int] = mapped_column(primary_key=True)
    member_id: Mapped[int] = mapped_column(Integer, ForeignKey("member.account_id"))
    book_id: Mapped[int] = mapped_column(Integer, ForeignKey("book.id"))   
    rating: Mapped[int] = mapped_column(Integer)
    submit_date: Mapped[date] = mapped_column(server_default=func.now())

    __table_args__ = (
      UniqueConstraint("member_id", "book_id", name="uq_rating_entry"),
      CheckConstraint(rating >= 1, name='ck_rating_min'),
      CheckConstraint(rating <= 10, name='ck_rating_max'),
    )