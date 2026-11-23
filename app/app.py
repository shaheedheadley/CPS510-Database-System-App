from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from db.connection import connect_url
from app.routes.branch_routes import branch
from app.routes.index_routes import index
from db.models import db

def create_app():
    app = Flask(__name__)
    app.register_blueprint(index, url_prefix='/')
    app.register_blueprint(branch, url_prefix='/')
    app.config["SQLALCHEMY_DATABASE_URI"] = connect_url

    db.init_app(app)

    return app