from sqlalchemy import create_engine, URL
import os
from dotenv import load_dotenv
from sqlalchemy.orm import sessionmaker
from datasource.model.base import Base
from datasource.model.game import Game
from datasource.model.board import Board
from datasource.model.user import User
from datasource.model.refresh_token import RefreshToken

load_dotenv()

database_url = URL.create(
    drivername="postgresql+psycopg",
    username=os.getenv("DB_USERNAME"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(database_url)
SessionLocal = sessionmaker(bind=engine)

def init_db():
    Base.metadata.create_all(engine)
