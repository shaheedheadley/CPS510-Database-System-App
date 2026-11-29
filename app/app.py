from flask import Flask
from db.connection import connect_url
from app.routes.branch_routes import branch
from app.routes.index_routes import index
from app.routes.libuser_routes import libuser
from app.routes.staff_routes import staff
from app.routes.member_routes import member
from app.routes.publisher_routes import publisher
from app.routes.author_routes import author
from app.routes.book_routes import book
from app.routes.authorworks_routes import authorworks
from app.routes.publisherworks_routes import publisherworks
from app.routes.bookcopy_routes import copy
from app.routes.loan_routes import loan
from app.routes.hold_routes import hold
from app.routes.readinglist_routes import readlist
from app.routes.rating_routes import rating

from db.models import db

# Defines function to create a flask app (including config) for use in run.py
def create_app():
    app = Flask(__name__)
    
    # Registers blueprints (routes) defined in routes folder (for modularity)
    app.register_blueprint(index, url_prefix='/')
    app.register_blueprint(branch, url_prefix='/')
    app.register_blueprint(libuser, url_prefix='/')
    app.register_blueprint(staff, url_prefix='/')
    app.register_blueprint(member, url_prefix='/')
    app.register_blueprint(publisher, url_prefix='/')
    app.register_blueprint(author, url_prefix='/')
    app.register_blueprint(book, url_prefix='/')
    app.register_blueprint(authorworks, url_prefix='/')
    app.register_blueprint(publisherworks, url_prefix='/')
    app.register_blueprint(copy, url_prefix='/')
    app.register_blueprint(loan, url_prefix='/')
    app.register_blueprint(hold, url_prefix='/')
    app.register_blueprint(readlist, url_prefix='/')
    app.register_blueprint(rating, url_prefix='/')
    
    # SQLalchemy + oracle db connection using connection string in connection.py
    app.config["SQLALCHEMY_DATABASE_URI"] = connect_url

    db.init_app(app)

    return app
