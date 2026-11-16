import oracledb
import dotenv
import os

dotenv.load_dotenv()

def connection():
    un = os.getenv("DB_USER")
    pw = os.getenv("DB_PASS")
    cs = os.getenv("DB_CONN")
    # un = "dtrakas"
    # pw = "03270031"
    # cs = "orsrv1.cs.torontomu.ca:1521/orcldb"

    conn = oracledb.connect(user=un, password=pw, dsn=cs)
    return conn