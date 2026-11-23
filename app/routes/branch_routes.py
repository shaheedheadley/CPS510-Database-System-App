from db.models import Branch
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines branch route(s) blueprint using "branch" identifier
branch = Blueprint('branch', __name__)

# Main branch route: retrieves all records in branch table and displays branch.html
# branch.html: displays all branch records and provides input fields for branch insertion/updating/deletion
@branch.route("/branch")
def branch_page():
    try:
        branches = Branch.query.order_by(Branch.id.asc()).all()
        return render_template('branch.html', branches=branches)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add branch route: retrieves input fields from branch.html, creates branch object, adds/commits to db
@branch.route("/branch/add", methods=["POST"])
def add_branch():
    try:
        name = request.form.get("name")
        address = request.form.get("address")
        email = request.form.get("email")
        phone = request.form.get("phone")

        if name != None and address != None and email != None:
            b = Branch(name=name, address=address, email=email, phone=phone)
            db.session.add(b)
            db.session.commit()

        return redirect('/branch')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update branch route: retrieves id + input fields from branch.html, gets existing object with id and updates
# Note: allows for only updating individual fields 
@branch.route("/branch/update", methods=["GET", "POST"])
def update_branch():
    try:
        id = request.form.get("id")
        name = request.form.get("name")
        address = request.form.get("address")
        email = request.form.get("email")
        phone = request.form.get("phone")
 
        branch = db.session.get(Branch, id)

        if name != "":
            branch.name = name
        if address != "":
            branch.address = address
        if email != "":
            branch.email = email
        if phone != "":
            branch.phone = phone
            
        db.session.commit()

        return redirect('/branch')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete branch route: retrieves branch through id passed from delete button on branch.html, and deletes
@branch.route("/branch/delete/<int:id>")
def delete_branch(id):
    try:
        data = db.session.get(Branch, id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/branch')
    
    except Exception as e:
        return render_template('error.html', e=e)