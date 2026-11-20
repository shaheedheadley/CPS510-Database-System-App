# import sqlalchemy as sa

# user_book_m2m = db.Table(
#     "user_book",
#     sa.Column("user_id", sa.ForeignKey(User.id), primary_key=True),
#     sa.Column("book_id", sa.ForeignKey(Book.id), primary_key=True),
# )
from typing import Optional

from sqlalchemy import (
    ForeignKey,
    String,
)
from sqlalchemy.orm import (
    DeclarativeBase,
    Mapped,
    mapped_column,
    relationship,
)

class Base(DeclarativeBase):
    pass

class Branch(Base):
    __tablename__ = "branch"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50))
    address: Mapped[str] = mapped_column(String(100))
    email: Mapped[str] = mapped_column(String(100), unique=True)
    phone: Mapped[Optional[str]] = mapped_column(String(12))

# CREATE TABLE branch (
#     id                  NUMBER(10) PRIMARY KEY,
#     name                VARCHAR2(50) NOT NULL,
#     address             VARCHAR2(100) NOT NULL,
#     email               VARCHAR2(100) UNIQUE,
#     phone               VARCHAR2(12)
# );

'''
CREATE TABLE lib_user (
    id                  NUMBER(10) PRIMARY KEY,
    first_name          VARCHAR2(50) NOT NULL,
    last_name           VARCHAR2(50) NOT NULL,
    email               VARCHAR2(50) UNIQUE NOT NULL,
    password            VARCHAR2(100) NOT NULL,
    phone               VARCHAR2(12),
    reg_date            DATE NOT NULL,
    branch_id           NUMBER(10),

    CONSTRAINT fk_libuser_branch
        FOREIGN KEY (branch_id) references branch(id)
);

CREATE TABLE staff (
    account_id          NUMBER(10) PRIMARY KEY,
  
    CONSTRAINT fk_staff_user
        FOREIGN KEY (account_id) REFERENCES lib_user(id)
        ON DELETE CASCADE
);

CREATE TABLE member (
    account_id          NUMBER(10) PRIMARY KEY,
          
    CONSTRAINT fk_member_user
        FOREIGN KEY (account_id) REFERENCES lib_user(id)
        ON DELETE CASCADE
);

CREATE TABLE publisher (
    id                  NUMBER(10) PRIMARY KEY,
    name                VARCHAR2(50) NOT NULL,
    email               VARCHAR2(50),
    phone               VARCHAR2(12)
);

CREATE TABLE author (
    id                  NUMBER(10) PRIMARY KEY,
    first_name          VARCHAR2(50) NOT NULL,
    last_name           VARCHAR2(50) NOT NULL
);

CREATE TABLE book (
    id                  NUMBER(10) PRIMARY KEY,
    isbn                VARCHAR2(20) UNIQUE NOT NULL,
    title               VARCHAR2(200) NOT NULL,
    genre               VARCHAR(20),
    pub_year            NUMBER(4),
    edition             VARCHAR2(20),
    language            VARCHAR2(30),

    CONSTRAINT ck_book_year 
        CHECK (pub_year BETWEEN 0001 AND 9999)
);

CREATE TABLE author_works (
    author_id           NUMBER(10),
    book_id             NUMBER(10),

    CONSTRAINT fk_authorwork_author
        FOREIGN KEY (author_id) REFERENCES author(id),

    CONSTRAINT fk_authorwork_book
        FOREIGN KEY (book_id) REFERENCES book(id),

    CONSTRAINT pk_authorwork_work
        PRIMARY KEY (author_id, book_id)
);

CREATE TABLE published_works (
    publisher_id        NUMBER(10),
    book_id             NUMBER(10),

    CONSTRAINT fk_pubwork_publisher
        FOREIGN KEY (publisher_id) REFERENCES publisher(id),

    CONSTRAINT fk_pubwork_book
        FOREIGN KEY (book_id) REFERENCES book(id),

    CONSTRAINT pk_pubwork_work
        PRIMARY KEY (publisher_id, book_id)
);

CREATE TABLE book_copy (
    id                  NUMBER(10) PRIMARY KEY,
    book_id             NUMBER(10) NOT NULL,
    branch_id           NUMBER(10) NOT NULL,
    condition           VARCHAR2(4) NOT NULL,
    status              VARCHAR2(9) NOT NULL,
        
    CONSTRAINT fk_copy_book
        FOREIGN KEY (book_id) REFERENCES book(id),
        
    CONSTRAINT fk_copy_branch
        FOREIGN KEY (branch_id) REFERENCES branch(id),
        
    CONSTRAINT ck_copy_condition
        CHECK (condition IN ('NEW', 'GOOD', 'FAIR', 'POOR')),
        
    CONSTRAINT ck_copy_status
        CHECK (status IN ('AVAILABLE', 'BORROWED', 'ON HOLD'))
);

CREATE TABLE loan (
    id                  NUMBER(10) PRIMARY KEY,
    member_id           NUMBER(10) NOT NULL,
    copy_id             NUMBER(10) NOT NULL,
    loan_date           DATE NOT NULL,
    due_date            DATE NOT NULL,
    return_date         DATE,
        
    CONSTRAINT fk_loan_member
        FOREIGN KEY (member_id) REFERENCES member(account_id),
        
    CONSTRAINT fk_loan_copy
        FOREIGN KEY (copy_id) REFERENCES book_copy(id)
);

CREATE TABLE hold (
    id                  NUMBER(10) PRIMARY KEY,
    member_id           NUMBER(10) NOT NULL,
    book_id             NUMBER(10) NOT NULL,
    hold_date           DATE NOT NULL,
    
    CONSTRAINT fk_hold_member
        FOREIGN KEY (member_id) REFERENCES member(account_id),
        
    CONSTRAINT fk_hold_book
        FOREIGN KEY (book_id) REFERENCES book(id)
);

CREATE TABLE reading_list (
    id                  NUMBER(10) PRIMARY KEY,
    member_id           NUMBER(10) NOT NULL,
    book_id             NUMBER(10) NOT NULL,
    add_date            DATE NOT NULL,
        
    CONSTRAINT fk_reading_list_member
        FOREIGN KEY (member_id) REFERENCES member(account_id),
        
    CONSTRAINT fk_reading_list_book
        FOREIGN KEY (book_id) REFERENCES book(id),
        
    CONSTRAINT uq_reading_list_entry
        UNIQUE (member_id, book_id)
);

CREATE TABLE rating (
    id                  NUMBER(10) PRIMARY KEY,
    book_id             NUMBER(10) NOT NULL,
    member_id           NUMBER(10) NOT NULL,
    rating              NUMBER(2) NOT NULL,
    submit_date         DATE NOT NULL,

    CONSTRAINT fk_rating_member
        FOREIGN KEY (member_id) REFERENCES member(account_id),
        
    CONSTRAINT fk_rating_book
        FOREIGN KEY (book_id) REFERENCES book(id),
        
    CONSTRAINT uq_rating_member_book
        UNIQUE (member_id, book_id),
        
    CONSTRAINT chk_rating_value
        CHECK (rating BETWEEN 1 AND 10)
) ;
'''