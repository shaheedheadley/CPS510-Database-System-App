from db.models import Publisher_works
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines publisherworks route(s) blueprint using "publisherworks" identifier
publisherworks = Blueprint('publisherworks', __name__)

# Main publisherworks route: retrieves all records in publisherworks table and displays publisherworks.html
# publisherworks.html: displays all publisherworks records and provides input fields for publisherworks insertion/updating/deletion
@publisherworks.route("/publisherworks")
def publisherworks_page():
    try:
        publisherworks = Publisher_works.query.order_by(Publisher_works.publisher_id.asc()).all()
        return render_template('publisherworks.html', publisherworks=publisherworks)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add publisherworks route: retrieves input fields from publisherworks.html, creates publisherworks object, adds/commits to db
@publisherworks.route("/publisherworks/add", methods=["POST"])
def add_publisherworks():
    try:
        publisher_id = request.form.get("publisher_id")
        book_id = request.form.get("book_id")

        if publisher_id != None and book_id != None:
            aw = Publisher_works(publisher_id=publisher_id, book_id=book_id)
            db.session.add(aw)
            db.session.commit()

        return redirect('/publisherworks')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Delete publisherworks route: retrieves publisherworks through account_id passed from delete button on publisherworks.html, and deletes
@publisherworks.route("/publisherworks/delete/<int:publisher_id>/<int:book_id>")
def delete_publisherworks(publisher_id, book_id):
    try:
        data = db.session.get(Publisher_works, (publisher_id, book_id))
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/publisherworks')
    
    except Exception as e:
        return render_template('error.html', e=e)