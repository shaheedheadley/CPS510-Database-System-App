from datetime import date

from db.models import Reading_list
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines readlist route(s) blueprint using "readlist" identifier
readlist = Blueprint('readlist', __name__)

# Main readlist route: retrieves all records in readlist table and displays readinglist.html
# readinglist.html: displays all readlist records and provides input fields for readlist insertion/updating/deletion
@readlist.route("/readlist")
def readlist_page():
    try:
        readlist = Reading_list.query.order_by(Reading_list.id.asc()).all()
        return render_template('readinglist.html', readlist=readlist)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add readlist route: retrieves input fields from readinglist.html, creates readlist object, adds/commits to db
@readlist.route("/readlist/add", methods=["POST"])
def add_readlist():
    try:
        member_id = request.form.get("member_id")
        book_id = request.form.get("book_id")
        add_date = request.form.get("add_date")

        if member_id != None and book_id != None and add_date != None:
            rl = Reading_list(member_id=member_id, book_id=book_id, add_date=date.fromisoformat(add_date))
            db.session.add(rl)
            db.session.commit()

        return redirect('/readlist')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update readlist route: retrieves id + input fields from readinglist.html, gets existing object with id and updates
# Note: allows for only updating individual fields 
@readlist.route("/readlist/update", methods=["GET", "POST"])
def update_readlist():
    try:
        id = request.form.get("id")
        member_id = request.form.get("member_id")
        book_id = request.form.get("book_id")
        add_date = request.form.get("add_date")
 
        rl = db.session.get(Reading_list, id)

        if member_id != "":
            rl.member_id = member_id
        if book_id != "":
            rl.book_id = book_id
        if add_date != "":
            rl.add_date = date.fromisoformat(add_date)
            
        db.session.commit()

        return redirect('/readlist')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete readlist route: retrieves readlist through id passed from delete button on readinglist.html, and deletes
@readlist.route("/readlist/delete/<int:id>")
def delete_readlist(id):
    try:
        data = db.session.get(Reading_list, id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/readlist')
    
    except Exception as e:
        return render_template('error.html', e=e)