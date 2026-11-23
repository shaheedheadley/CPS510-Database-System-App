from db.models import Member
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines member route(s) blueprint using "member" identifier
member = Blueprint('member', __name__)

# Main member route: retrieves all records in member table and displays member.html
# member.html: displays all member records and provides input fields for member insertion/updating/deletion
@member.route("/member")
def member_page():
    try:
        member = Member.query.order_by(Member.account_id.asc()).all()
        return render_template('member.html', member=member)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add member route: retrieves input fields from member.html, creates member object, adds/commits to db
@member.route("/member/add", methods=["POST"])
def add_member():
    try:
        account_id = request.form.get("account_id")

        if account_id != None:
            s = Member(account_id=account_id)
            db.session.add(s)
            db.session.commit()

        return redirect('/member')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update member route: retrieves account_id from member.html, gets existing object with account_id and updates
@member.route("/member/update", methods=["GET", "POST"])
def update_member():
    try:
        account_id = request.form.get("account_id")
 
        s = db.session.get(Member, account_id)

        if account_id != "":
            s.account_id = account_id
            
        db.session.commit()

        return redirect('/member')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete member route: retrieves member through account_id passed from delete button on member.html, and deletes
@member.route("/member/delete/<int:account_id>")
def delete_member(account_id):
    try:
        data = db.session.get(Member, account_id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/member')
    
    except Exception as e:
        return render_template('error.html', e=e)