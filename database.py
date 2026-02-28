# backend/database.py
from sqlalchemy import create_engine # Correct
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

# Replace 'user', 'password', and 'lms_db' with your actual Postgres credentials
SQLALCHEMY_DATABASE_URL = "postgresql://postgres:satyam@localhost/lms"

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependency to get a DB session in your FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()