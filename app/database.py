from datetime import time
from logging import config
from psycopg2.extras import RealDictCursor
import psycopg2
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from .config import settings

SQLALCEMY_DATABASE_URL = f"postgresql://{settings.database_username}:{settings.database_password}@{settings.database_hostname}:{int(settings.database_port)}/{settings.database_name}"

engine = create_engine(SQLALCEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


while True:
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="fastApi",
            user="postgres",
            password="Proammarinfoz4",
            cursor_factory=RealDictCursor,
        )
        cur = conn.cursor()
        print("Database connected successfully ")
        break
    except Exception as error:
        print("Connection to Database was failed")
        print("Error: ", error)
        time.sleep(2)
