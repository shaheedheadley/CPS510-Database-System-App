from flask import Blueprint
from flask.templating import render_template

index = Blueprint('index', __name__)

@index.route("/")
def home_page():
    return render_template('index.html')