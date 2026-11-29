from db.models import Publisher
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines publisher route(s) blueprint using "publisher" identifier
publisher = Blueprint('publisher', __name__)

# Main publisher route: retrieves all records in Publisher table and displays publisher.html
# publisher.html: displays all publisher records and provides input fields for publisher insertion/updating/deletion
@publisher.route("/publisher")
def publisher_page():
    try:
        publishers = Publisher.query.order_by(Publisher.id.asc()).all()
        return render_template('publisher.html', publishers=publishers)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add publisher route: retrieves input fields from publisher.html, creates publisher object, adds/commits to db
@publisher.route("/publisher/add", methods=["POST"])
def add_publisher():
    try:
        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")

        if name != None and email != None:
            p = Publisher(name=name, email=email, phone=phone)
            db.session.add(p)
            db.session.commit()

        return redirect('/publisher')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update publisher route: retrieves id + input fields from publisher.html, gets existing object with id and updates
# Note: allows for only updating individual fields 
@publisher.route("/publisher/update", methods=["GET", "POST"])
def update_publisher():
    try:
        id = request.form.get("id")
        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
 
        p = db.session.get(Publisher, id)

        if name != "":
            p.name = name
        if email != "":
            p.email = email
        if phone != "":
            p.phone = phone
            
        db.session.commit()

        return redirect('/publisher')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete publisher route: retrieves publisher through id passed from delete button on publisher.html, and deletes
@publisher.route("/publisher/delete/<int:id>")
def delete_publisher(id):
    try:
        data = db.session.get(Publisher, id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/publisher')
    
    except Exception as e:
        return render_template('error.html', e=e)