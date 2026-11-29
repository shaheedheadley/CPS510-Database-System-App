from db.models import Author
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines author route(s) blueprint using "author" identifier
author = Blueprint('author', __name__)

# Main author route: retrieves all records in author table and displays author.html
# author.html: displays all author records and provides input fields for author insertion/updating/deletion
@author.route("/author")
def author_page():
    try:
        authors = Author.query.order_by(Author.id.asc()).all()
        return render_template('author.html', authors=authors)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add author route: retrieves input fields from author.html, creates author object, adds/commits to db
@author.route("/author/add", methods=["POST"])
def add_author():
    try:
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")

        if first_name != None and last_name != None:
            a = Author(first_name=first_name, last_name=last_name)
            db.session.add(a)
            db.session.commit()

        return redirect('/author')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update author route: retrieves id + input fields from author.html, gets existing object with id and updates
# Note: allows for only updating individual fields 
@author.route("/author/update", methods=["GET", "POST"])
def update_author():
    try:
        id = request.form.get("id")
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
 
        a = db.session.get(Author, id)

        if first_name != "":
            a.first_name = first_name
        if last_name != "":
            a.last_name = last_name
            
        db.session.commit()

        return redirect('/author')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete author route: retrieves author through id passed from delete button on author.html, and deletes
@author.route("/author/delete/<int:id>")
def delete_author(id):
    try:
        data = db.session.get(Author, id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/author')
    
    except Exception as e:
        return render_template('error.html', e=e)