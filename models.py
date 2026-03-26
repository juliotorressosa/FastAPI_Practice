from database_connection import Base
from sqlalchemy import Column,Integer,BigInteger, String, Boolean, ForeignKey, VARCHAR, Numeric, TIMESTAMP, func


class Users(Base):
    __tablename__= 'users'
    id              = Column(BigInteger,primary_key=True, index=True,autoincrement=True)
    store_id        = Column(BigInteger,nullable=False)
    role_id         = Column(BigInteger,nullable=False)
    username        = Column(VARCHAR(100),unique=True,nullable=False)
    email           = Column(VARCHAR(200),unique=True,nullable=False)
    hashed_password = Column(VARCHAR(255),nullable=False)
    active          = Column(Boolean,default=True,nullable=False)
    created_at      = Column(TIMESTAMP(timezone=True),server_default=func.now())
    
    
class Customers(Base):  # class name should be PascalCase (see below)
    __tablename__ = 'customers'
    id         = Column(BigInteger,primary_key=True,index=True,autoincrement=True)
    first_name = Column(VARCHAR(100), nullable=False)
    last_name  = Column(VARCHAR(100), nullable=False)
    email      = Column(VARCHAR(200), unique=True, nullable=False)
    phone      = Column(VARCHAR(30))
    address    = Column(String)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())
    

class Products(Base):
    __tablename__= 'products'
    id            = Column(BigInteger,primary_key=True, index=True,autoincrement=True)
    sku           = Column(VARCHAR(50),nullable=False, unique=True)
    name          = Column(VARCHAR(200), nullable=False)
    description   = Column(String)
    unit_price    = Column(Numeric(10,2),nullable=False)
    stock_quantity = Column(BigInteger,default=0)
    category_id    = Column(BigInteger)