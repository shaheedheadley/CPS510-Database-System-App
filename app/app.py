from flask import Flask
from app.routes.branch_routes import branch

def create_app():
    app = Flask(__name__)
    app.register_blueprint(branch, url_prefix='/api')
    return app