from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database.models import Base

#  MySQL connection details
USERNAME = "root"         # your MySQL user
PASSWORD = "5468"         # your MySQL password
HOST = "localhost"
PORT = "3306"
DATABASE = "resume_analyzer"

#  SQLAlchemy-compatible MySQL connection string
DATABASE_URL = f"mysql+mysqlconnector://{USERNAME}:{PASSWORD}@{HOST}:{PORT}/{DATABASE}"

#  SQLAlchemy engine (remove echo=True in production)
engine = create_engine(DATABASE_URL, echo=False)

#  SQLAlchemy session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#  Create all tables from models.py
def init_db():
    Base.metadata.create_all(bind=engine)
