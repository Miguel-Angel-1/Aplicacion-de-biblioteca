import mysql.connector
from config import db_config

def get_db():
    return mysql.connector.connect(**db_config)