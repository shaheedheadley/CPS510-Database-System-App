from db.models import Author_works
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines authorworks route(s) blueprint using "authorworks" identifier
authorworks = Blueprint('authorworks', __name__)

# Main authorworks route: retrieves all records in authorworks table and displays authorworks.html
# authorworks.html: displays all authorworks records and provides input fields for authorworks insertion/updating/deletion
@authorworks.route("/authorworks")
def authorworks_page():
    try:
        authorworks = Author_works.query.order_by(Author_works.author_id.asc()).all()
        return render_template('authorworks.html', authorworks=authorworks)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add authorworks route: retrieves input fields from authorworks.html, creates authorworks object, adds/commits to db
@authorworks.route("/authorworks/add", methods=["POST"])
def add_authorworks():
    try:
        author_id = request.form.get("author_id")
        book_id = request.form.get("book_id")

        if author_id != None and book_id != None:
            aw = Author_works(author_id=author_id, book_id=book_id)
            db.session.add(aw)
            db.session.commit()

        return redirect('/authorworks')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Delete authorworks route: retrieves authorworks through account_id passed from delete button on authorworks.html, and deletes
@authorworks.route("/authorworks/delete/<int:author_id>/<int:book_id>")
def delete_authorworks(author_id, book_id):
    try:
        data = db.session.get(Author_works, (author_id, book_id))
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/authorworks')
    
    except Exception as e:
        return render_template('error.html', e=e)