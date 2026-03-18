### Connects to the PostgreSQL database "Practice_project"

from sqlalchemy.orm import sessionmaker,declarative_base
from sqlalchemy import create_engine



SQLALCHEMY_DATABASE_URL = 'postgresql://postgres:admin1234@localhost/practice_project'
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False,autoflush=False,bind=engine)

Base = declarative_base()