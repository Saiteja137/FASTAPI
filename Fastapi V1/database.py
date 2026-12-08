from sqlalchemy.orm import sessionmaker
from sqlalchemy import create_engine

db_url="postgresql+psycopg2://postgres:Saitheja%40137@localhost:5432/fastapi"
engine=create_engine(db_url)

session = sessionmaker(autocommit=False, autoflush=False, bind=engine)