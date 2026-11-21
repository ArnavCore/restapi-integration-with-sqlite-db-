# this file is for db connection and sessions 
from sqlmodel import SQLModel , create_engine , Session
from dotenv import load_dotenv
import os

# loading the env file  
load_dotenv()

#reading db url 
db_url = os.getenv("DB_URL")

engine = create_engine(db_url , 
                       connect_args={"check_same_thread": False}
                       )

def get_session():
    with Session(engine) as session :
        yield session 
        
