from flask import Flask
from db.connection import connect_url
from app.routes.branch_routes import branch
from app.routes.index_routes import index
from app.routes.libuser_routes import libuser
from app.routes.staff_routes import staff
from app.routes.member_routes import member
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
    
    # SQLalchemy + oracle db connection using connection string in connection.py
    app.config["SQLALCHEMY_DATABASE_URI"] = connect_url

    db.init_app(app)

    return app
