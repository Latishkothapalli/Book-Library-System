from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import logging
from .config import SQLALCHEMY_DATABASE_URL

# Try to create engine for MySQL, fallback to SQLite if MySQL fails
try:
    # Create engine for MySQL
    engine = create_engine(SQLALCHEMY_DATABASE_URL)
    # Test connection
    with engine.connect() as conn:
        pass
    print("Successfully connected to MySQL database")
except Exception as e:
    print(f"MySQL connection failed: {e}")
    print("Falling back to SQLite database")
    # Fallback to SQLite
    SQLALCHEMY_DATABASE_URL = "sqlite:///./books.db"
    engine = create_engine(
        SQLALCHEMY_DATABASE_URL, 
        connect_args={"check_same_thread": False}
    )

# Session
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for models
Base = declarative_base()

# DB dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
