from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker
from sqlalchemy.ext.declarative import declarative_base
from app import models

SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db" # where to connect, in this case a SQLite database file named sql_app.db in the current directory

engine = create_engine( # engine is the connection to the database
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}, # SQLite specific argument to allow multiple threads to access the database
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # Factory that creates database sessions 

# defining the database models using SQL Alchemy's ORM

class Base (DeclarativeBase):
    pass

# creates the tables in the database based on the defined models, if tables do not exist already 
# for testing purposes just a sqllite db 
Base.metadata.create_all(bind=engine)  

