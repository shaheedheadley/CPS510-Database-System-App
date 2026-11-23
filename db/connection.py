from sqlalchemy import URL
import dotenv
import os

# Loading .env values to hide private login fields
dotenv.load_dotenv()

# Database connection string for use in app.py
connect_url = URL.create(
    "oracle+oracledb",
    username = os.getenv("DB_USER"),
    password = os.getenv("DB_PASS"),
    host = os.getenv("DB_HOST"),
    port = int(os.getenv("DB_PORT")),
    query = {"service_name": os.getenv("DB_SN")},
)

# OracleDB Connection (without SQLalchemy)
# def connection():
#     un = os.getenv("DB_USER")
#     pw = os.getenv("DB_PASS")
#     cs = os.getenv("DB_CONN")

#     conn = oracledb.connect(user=un, password=pw, dsn=cs)
#     return conn