from datetime import date

from db.models import Hold
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines hold route(s) blueprint using "hold" identifier
hold = Blueprint('hold', __name__)

# Main hold route: retrieves all records in hold table and displays hold.html
# hold.html: displays all hold records and provides input fields for hold insertion/updating/deletion
@hold.route("/hold")
def hold_page():
    try:
        holds = Hold.query.order_by(Hold.id.asc()).all()
        return render_template('hold.html', holds=holds)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add hold route: retrieves input fields from hold.html, creates hold object, adds/commits to db
@hold.route("/hold/add", methods=["POST"])
def add_hold():
    try:
        member_id = request.form.get("member_id")
        book_id = request.form.get("book_id")
        hold_date = request.form.get("hold_date")

        if member_id != None and book_id != None and hold_date != None:
            h = Hold(member_id=member_id, book_id=book_id, hold_date=date.fromisoformat(hold_date))
            db.session.add(h)
            db.session.commit()

        return redirect('/hold')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update hold route: retrieves id + input fields from hold.html, gets existing object with id and updates
# Note: allows for only updating individual fields 
@hold.route("/hold/update", methods=["GET", "POST"])
def update_hold():
    try:
        id = request.form.get("id")
        member_id = request.form.get("member_id")
        book_id = request.form.get("book_id")
        hold_date = request.form.get("hold_date")
        print(id)
        print(member_id)
        print(book_id)
        print(hold_date)
        h = db.session.get(Hold, id)
        print(h)

        if member_id != "":
            print("here meember")
            h.member_id = member_id
        if book_id != "":
            print("here nook")
            h.book_id = book_id
        if hold_date != "":
            print("here holddae")
            h.hold_date = date.fromisoformat(hold_date)
            
        db.session.commit()

        return redirect('/hold')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete hold route: retrieves hold through id passed from delete button on hold.html, and deletes
@hold.route("/hold/delete/<int:id>")
def delete_hold(id):
    try:
        data = db.session.get(Hold, id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/hold')
    
    except Exception as e:
        return render_template('error.html', e=e)