from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url = "postgresql://postgres:trust@localhost:5432/APIproduct"
engine= create_engine(db_url)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)