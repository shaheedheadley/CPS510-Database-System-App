import flask_sqlalchemy as sq
import oracledb
import dotenv
import os

from sqlalchemy import URL

# Loading .env values to hide private login fields
dotenv.load_dotenv()

# SQLalchemy + oracle db connection
# engine = sq.create_engine(
#     "oracle+oracledb://@",
#     connect_args={
#         "user": os.getenv("DB_USER"),
#         "password": os.getenv("DB_PASS"),
#         "host": os.getenv("DB_HOST"),
#         "port": os.getenv("DB_PORT"),
#         "service_name": os.getenv("DB_SN"),      
#     },
# )

# OracleDB Connection (without SQLalchemy)

# def connection():
#     un = os.getenv("DB_USER")
#     pw = os.getenv("DB_PASS")
#     cs = os.getenv("DB_CONN")

#     conn = oracledb.connect(user=un, password=pw, dsn=cs)
#     return conn



connect_url = URL.create(
    "oracle+oracledb",
    username = os.getenv("DB_USER"),
    password = os.getenv("DB_PASS"),
    host = os.getenv("DB_HOST"),
    port = int(os.getenv("DB_PORT")),
    query = {"service_name": os.getenv("DB_SN")},
)








# notes
# fourth commit with branch functionality
# fifth introduce functionality for all 13 other tables
# commit n ship it