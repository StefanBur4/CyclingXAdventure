from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base() # Base class for all models, used to create tables in the database

SQLALCHEMY_DATABASE_URL = "sqlite:///./sql_app.db" # where to connect, in this case a SQLite database file named sql_app.db in the current directory

engine = create_engine( # engine is the connection to the database
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}, # SQLite specific argument to allow multiple threads to access the database
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine) # Factory that creates database sessions 

# defining the database models using SQL Alchemy's ORM

# class Base (DeclarativeBase):
#     pass

