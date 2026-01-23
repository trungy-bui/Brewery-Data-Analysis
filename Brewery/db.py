import os
from sqlalchemy import create_engine
import psycopg2
from dotenv import load_dotenv

load_dotenv()

DB_URL = (
    f"postgresql+psycopg2://"
    f"{os.getenv('PG_USER')}:{os.getenv('PG_PASSWORD')}"
    f"@{os.getenv('PG_HOST')}:{os.getenv('PG_PORT')}"
    f"/{os.getenv('PG_DATABASE')}"
)

engine = create_engine(DB_URL)

def get_conn():
    return engine.connect()

def get_cursor():
    conn = psycopg2.connect(
        database=os.getenv("PG_DATABASE"),
        user=os.getenv("PG_USER"),
        password='welcometotas@123',
        host=os.getenv("PG_HOST"),
        port=os.getenv("PG_PORT"),
    )
    conn.autocommit = True
    return conn.cursor()