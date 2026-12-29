import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
#dotenv reads env variables from .env file and loads them into the environment variables
from dotenv import load_dotenv 

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

DATABASE_URL = (
    f"mysql+pymysql://{DB_USER}:{DB_PASSWORD}@" #mysql+pymysql://root:YOUR_PASSWORD@localhost:3306/url_shortener
    f"{DB_HOST}:{DB_PORT}/{DB_NAME}"
) #do not print ever

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()