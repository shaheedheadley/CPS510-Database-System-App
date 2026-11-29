from datetime import date

from db.models import Loan
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines loan route(s) blueprint using "loan" identifier
loan = Blueprint('loan', __name__)

# Main loan route: retrieves all records in loan table and displays loan.html
# loan.html: displays all loan records and provides input fields for loan insertion/updating/deletion
@loan.route("/loan")
def loan_page():
    try:
        loans = Loan.query.order_by(Loan.id.asc()).all()
        return render_template('loan.html', loans=loans)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add loan route: retrieves input fields from loan.html, creates loan object, adds/commits to db
@loan.route("/loan/add", methods=["POST"])
def add_loan():
    try:
        member_id = request.form.get("member_id")
        copy_id = request.form.get("copy_id")
        loan_date = request.form.get("loan_date")
        due_date = request.form.get("due_date")
        return_date = request.form.get("return_date")
        return_fixed = None if return_date == "" else date.fromisoformat(return_date)


        if member_id != None and copy_id != None and loan_date != None and due_date != None:
            l = Loan(member_id=member_id, copy_id=copy_id, loan_date=date.fromisoformat(loan_date), 
                     due_date=date.fromisoformat(due_date), return_date=return_fixed)
            db.session.add(l)
            db.session.commit()

        return redirect('/loan')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update loan route: retrieves id + input fields from loan.html, gets existing object with id and updates
# Note: allows for only updating individual fields 
@loan.route("/loan/update", methods=["GET", "POST"])
def update_loan():
    try:
        id = request.form.get("id")
        member_id = request.form.get("member_id")
        copy_id = request.form.get("copy_id")
        loan_date = request.form.get("loan_date")
        due_date = request.form.get("due_date")
        return_date = request.form.get("return_date")
 
        l = db.session.get(Loan, id)

        if member_id != "":
            print("member")
            l.member_id = member_id
        if copy_id != "":
            print("copy")
            l.copy_id = copy_id
        if loan_date != "":
            print("loan")
            l.loan_date = date.fromisoformat(loan_date)
        if due_date != "":
            print("due")
            l.due_date = date.fromisoformat(due_date)
        if return_date != "":
            print("return")
            l.return_date = date.fromisoformat(return_date)
            
        db.session.commit()

        return redirect('/loan')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete loan route: retrieves loan through id passed from delete button on loan.html, and deletes
@loan.route("/loan/delete/<int:id>")
def delete_loan(id):
    try:
        data = db.session.get(Loan, id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/loan')
    
    except Exception as e:
        return render_template('error.html', e=e)