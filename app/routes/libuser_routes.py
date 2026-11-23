from datetime import date

from db.models import Lib_user
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines lib_user route(s) blueprint using "libuser" identifier
libuser = Blueprint('libuser', __name__)

# Main libuser route: retrieves all records in lib_user table and displays lib_user.html
# lib_user.html: displays all lib_user records and provides input fields for lib user insertion/updating/deletion
@libuser.route("/libuser")
def libuser_page():
    try:
        users = Lib_user.query.order_by(Lib_user.id.asc()).all()
        return render_template('libuser.html', users=users)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add libuser route: retrieves input fields from lib_user.html, creates lib user object, adds/commits to db
@libuser.route("/libuser/add", methods=["POST"])
def add_libuser():
    try:
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        email = request.form.get("email")
        password = request.form.get("password")
        phone = request.form.get("phone")

        # Parsing date in form "YYYY-MM-DD" to python date format for lib_user model
        reg_date = request.form.get("reg_date")
        fixed_reg_date = date.fromisoformat(reg_date)
        
        branch_id = request.form.get("branch_id")

        print(reg_date)

        if first_name != None and last_name != None and email != None and password != None and fixed_reg_date != None:
            lu = Lib_user(first_name=first_name, last_name=last_name, email=email, password=password, 
                          phone=phone, reg_date=fixed_reg_date, branch_id=branch_id)
            db.session.add(lu)
            db.session.commit()

        return redirect('/libuser')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update libuser route: retrieves id + input fields from lib_user.html, gets existing object with id and updates
# Note: also allows for only updating individual fields 
@libuser.route("/libuser/update", methods=["GET", "POST"])
def update_libuser():
    try:
        id = request.form.get("id")
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        email = request.form.get("email")
        password = request.form.get("password")
        phone = request.form.get("phone")
        reg_date = request.form.get("reg_date")
        branch_id = request.form.get("branch_id")
 
        lu = db.session.get(Lib_user, id)

        if first_name != "": lu.first_name = first_name
        if last_name != "": lu.last_name = last_name
        if email != "": lu.email = email
        if password != "": lu.password = password
        if phone != "": lu.phone = phone
        if reg_date != "": 
            fixed_reg_date = date.fromisoformat(reg_date)
            lu.reg_date = fixed_reg_date
        if branch_id != "": lu.branch_id = branch_id
            
        db.session.commit()

        return redirect('/libuser')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete libuser route: retrieves lib_user through id passed from delete button on lib_user.html, and deletes
@libuser.route("/libuser/delete/<int:id>")
def delete_libuser(id):
    try:
        data = db.session.get(Lib_user, id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/libuser')
    
    except Exception as e:
        return render_template('error.html', e=e)