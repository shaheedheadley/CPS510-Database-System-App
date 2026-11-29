from db.models import Book_copy
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines copy route(s) blueprint using "copy" identifier
copy = Blueprint('copy', __name__)

# Main copy route: retrieves all records in copy table and displays copy.html
# bookcopy.html: displays all copy records and provides input fields for copy insertion/updating/deletion
@copy.route("/copy")
def copy_page():
    try:
        copies = Book_copy.query.order_by(Book_copy.id.asc()).all()
        return render_template('bookcopy.html', copies=copies)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add copy route: retrieves input fields from bookcopy.html, creates copy object, adds/commits to db
@copy.route("/copy/add", methods=["POST"])
def add_copy():
    try:
        book_id = request.form.get("book_id")
        branch_id = request.form.get("branch_id")
        condition = request.form.get("condition")
        status = request.form.get("status")

        if book_id != None and branch_id != None and condition != None and status != None:
            bc = Book_copy(book_id=book_id, branch_id=branch_id, condition=condition, status=status)
            db.session.add(bc)
            db.session.commit()

        return redirect('/copy')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update copy route: retrieves id + input fields from bookcopy.html, gets existing object with id and updates
# Note: allows for only updating individual fields 
@copy.route("/copy/update", methods=["GET", "POST"])
def update_copy():
    try:
        id = request.form.get("id")
        book_id = request.form.get("book_id")
        branch_id = request.form.get("branch_id")
        condition = request.form.get("condition")
        status = request.form.get("status")
 
        bc = db.session.get(Book_copy, id)

        if book_id != "":
            bc.book_id = book_id
        if branch_id != "":
            bc.branch_id = branch_id
        if condition != "":
            bc.condition = condition
        if status != "":
            bc.status = status
            
        db.session.commit()

        return redirect('/copy')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete copy route: retrieves copy through id passed from delete button on bookcopy.html, and deletes
@copy.route("/copy/delete/<int:id>")
def delete_copy(id):
    try:
        data = db.session.get(Book_copy, id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/copy')
    
    except Exception as e:
        return render_template('error.html', e=e)