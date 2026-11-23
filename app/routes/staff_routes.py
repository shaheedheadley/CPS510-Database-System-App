from db.models import Staff
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines staff route(s) blueprint using "staff" identifier
staff = Blueprint('staff', __name__)

# Main staff route: retrieves all records in staff table and displays staff.html
# staff.html: displays all staff records and provides input fields for staff insertion/updating/deletion
@staff.route("/staff")
def staff_page():
    try:
        staff = Staff.query.order_by(Staff.account_id.asc()).all()
        return render_template('staff.html', staff=staff)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add staff route: retrieves input fields from staff.html, creates staff object, adds/commits to db
@staff.route("/staff/add", methods=["POST"])
def add_staff():
    try:
        account_id = request.form.get("account_id")

        if account_id != None:
            s = Staff(account_id=account_id)
            db.session.add(s)
            db.session.commit()

        return redirect('/staff')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update staff route: retrieves account_id from staff.html, gets existing object with account_id and updates
@staff.route("/staff/update", methods=["GET", "POST"])
def update_staff():
    try:
        account_id = request.form.get("account_id")
 
        s = db.session.get(Staff, account_id)

        if account_id != "":
            s.account_id = account_id
            
        db.session.commit()

        return redirect('/staff')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete staff route: retrieves staff through account_id passed from delete button on staff.html, and deletes
@staff.route("/staff/delete/<int:account_id>")
def delete_staff(account_id):
    try:
        data = db.session.get(Staff, account_id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/staff')
    
    except Exception as e:
        return render_template('error.html', e=e)