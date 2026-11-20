# from flask import Flask
# from app.routes.branch import branch

# import json
# from app.db.dbconn import connection

# app = Flask(__name__)

# def to_json(cursor):
#     cols = [col[0] for col in cursor.description]
#     rows = [dict(zip(cols, row)) for row in cursor.fetchall()]
#     output = json.dumps(rows, default=str)
#     return output

# @app.route('/')
# def hello():
#     return 'CPS510 DMBS'

# @app.route('/branch', methods=['GET'])
# def get_branch():
#     conn = connection()
#     cursor = conn.cursor()
#     cursor.execute("SELECT * FROM branch")
#     print(to_json(cursor))
    
#     conn.close()
#     return 'success'

# def create_app():
#     app = Flask(__name__)
#     with app.app_context():
#         app.register_blueprint(branch, url_prefix="/branch")

# app = create_app()

# if __name__=='__main__':
#     app.run(debug=True)

from app.app import create_app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)