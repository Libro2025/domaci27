import os
import pymysql
from dotenv import load_dotenv

load_dotenv()

def connect_to_db():
    connection = pymysql.connect(
        host="127.0.0.1",
        user="root",
        password=os.environ["DB_PASSWORD"],
        database="library",
        port=3306,
        cursorclass=pymysql.cursors.DictCursor
    )
    return connection
