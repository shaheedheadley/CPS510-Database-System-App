from flask import Flask
import json
from db import connection

app = Flask(__name__)

def to_json(cursor):
    cols = [col[0] for col in cursor.description]
    rows = [dict(zip(cols, row)) for row in cursor.fetchall()]
    output = json.dumps(rows, default=str)
    return output

@app.route('/')
def hello():
    return 'CPS510 DMBS'

@app.route('/branch', methods=['GET'])
def get_branch():
    conn = connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM branch")
    print(to_json(cursor))
    
    conn.close()
    return 'success'

if __name__=='__main__':
    app.run(debug=True)