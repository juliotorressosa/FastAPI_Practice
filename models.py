from database_connection import Base
from sqlalchemy import Column,Integer,String,Boolean,ForeignKey,VARCHAR,TIMESTAMP

class customers(Base):
    __tablename__='customers'
    id = Column(Integer,primary_key=True,index=True)
    first_name = Column(VARCHAR)
    last_name = Column(VARCHAR)
    email = Column(VARCHAR)
    phone = Column(VARCHAR)
    address = Column(String)
    created_at = Column(TIMESTAMP)