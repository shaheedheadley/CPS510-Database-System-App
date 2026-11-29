from db.models import Book
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines book route(s) blueprint using "book" identifier
book = Blueprint('book', __name__)

# Main book route: retrieves all records in book table and displays book.html
# book.html: displays all book records and provides input fields for book insertion/updating/deletion
@book.route("/book")
def book_page():
    try:
        books = Book.query.order_by(Book.id.asc()).all()
        return render_template('book.html', books=books)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add book route: retrieves input fields from book.html, creates book object, adds/commits to db
@book.route("/book/add", methods=["POST"])
def add_book():
    try:
        isbn = request.form.get("isbn")
        title = request.form.get("title")
        genre = request.form.get("genre")
        pub_year = request.form.get("pub_year")
        edition = request.form.get("edition")
        language = request.form.get("language")

        if isbn != None and title != None:
            b = Book(isbn=isbn, title=title, genre=genre, pub_year=pub_year, edition=edition, language=language)
            db.session.add(b)
            db.session.commit()

        return redirect('/book')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update book route: retrieves id + input fields from book.html, gets existing object with id and updates
# Note: allows for only updating individual fields 
@book.route("/book/update", methods=["GET", "POST"])
def update_book():
    try:
        id = request.form.get("id")
        isbn = request.form.get("isbn")
        title = request.form.get("title")
        genre = request.form.get("genre")
        pub_year = request.form.get("pub_year")
        edition = request.form.get("edition")
        language = request.form.get("language")
 
        b = db.session.get(Book, id)

        if isbn != "":
            b.isbn = isbn
        if title != "":
            b.title = title
        if genre != "":
            b.genre = genre
        if pub_year != "":
            b.pub_year = pub_year
        if edition != "":
            b.edition = edition
        if language != "":
            b.language = language
            
        db.session.commit()

        return redirect('/book')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete book route: retrieves book through id passed from delete button on book.html, and deletes
@book.route("/book/delete/<int:id>")
def delete_book(id):
    try:
        data = db.session.get(Book, id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/book')
    
    except Exception as e:
        return render_template('error.html', e=e)