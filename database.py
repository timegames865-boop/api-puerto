from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.ext.declarative import declarative_base

URL_BASE_DE_DATOS = "sqlite:///./puerto.db"

motor = create_engine(URL_BASE_DE_DATOS, connect_args={"check_same_thread": False})

sesionLocal = sessionmaker(autocommit= False, autoflush = False, bind=motor)

Base = declarative_base()