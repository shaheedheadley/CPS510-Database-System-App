from datetime import date

from db.models import Rating
from db.models import db
from flask import request, redirect, Blueprint
from flask.templating import render_template

# Defines rating route(s) blueprint using "rating" identifier
rating = Blueprint('rating', __name__)

# Main rating route: retrieves all records in rating table and displays rating.html
# rating.html: displays all rating records and provides input fields for rating insertion/updating/deletion
@rating.route("/rating")
def rating_page():
    try:
        ratings = Rating.query.order_by(Rating.id.asc()).all()
        return render_template('rating.html', ratings=ratings)
    
    except Exception as e:
        # If any error occurs, render error.html and pass exception string for output on page
        return render_template('error.html', e=e)

# Add rating route: retrieves input fields from rating.html, creates rating object, adds/commits to db
@rating.route("/rating/add", methods=["POST"])
def add_rating():
    try:
        member_id = request.form.get("member_id")
        book_id = request.form.get("book_id")
        rating = request.form.get("rating")
        submit_date = request.form.get("submit_date")

        if member_id != None and book_id != None and rating != None and submit_date != None:
            r = Rating(member_id=member_id, book_id=book_id, rating=rating, submit_date=date.fromisoformat(submit_date))
            db.session.add(r)
            db.session.commit()

        return redirect('/rating')
    
    except Exception as e:
        return render_template('error.html', e=e)    

# Update rating route: retrieves id + input fields from rating.html, gets existing object with id and updates
# Note: allows for only updating individual fields 
@rating.route("/rating/update", methods=["GET", "POST"])
def update_rating():
    try:
        id = request.form.get("id")
        member_id = request.form.get("member_id")
        book_id = request.form.get("book_id")
        rating = request.form.get("rating")
        submit_date = request.form.get("submit_date")
 
        r = db.session.get(Rating, id)

        if member_id != "":
            r.member_id = member_id
        if book_id != "":
            r.book_id = book_id
        if rating != "":
            r.rating = rating
        if submit_date != "":
            r.submit_date = date.fromisoformat(submit_date)
            
        db.session.commit()

        return redirect('/rating')
    
    except Exception as e:
        return render_template('error.html', e=e)

# Delete rating route: retrieves rating through id passed from delete button on rating.html, and deletes
@rating.route("/rating/delete/<int:id>")
def delete_rating(id):
    try:
        data = db.session.get(Rating, id)
        db.session.delete(data)                                             
        db.session.commit()
        return redirect('/rating')
    
    except Exception as e:
        return render_template('error.html', e=e)