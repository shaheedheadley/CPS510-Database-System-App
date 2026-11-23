from flask import Blueprint
from flask.templating import render_template

# Defines index route(s) blueprint using "index" identifier
index = Blueprint('index', __name__)

# Main landing page with information, using index.html
@index.route("/")
def home_page():
    return render_template('index.html')