from sqlalchemy import create_engine  #create engone is a fx that creates the connection
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker  #a fx that produces database sessions on demand

DATABASE_URL = "sqlite:///./grades.db"  #this strings tells the sqlalchemy where our DB lives

# The engine is the actual connection to the database, it uses the url tp know where to connect
engine= create_engine(DATABASE_URL, connect_args={"check_same_thread":False})


## SessionLocal - blueprint for creating session
SessionLocal= sessionmaker(autoflash=False, autocomit=False, bind=engine)

## Base is the parent class for all our database models. class Student(base)
# SQLAlchemy knows Student is database table
Base= declarative_base()

def get_db():
    db= SessionLocal  #creates a fresh database session
    try:
        yield db  #yield gives the session to  whoever called get_db and PAUSES here
    finally:
        db.close() # closes the session and returns the connection. Cleanup happens
