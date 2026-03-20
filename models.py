from database_connection import Base
from sqlalchemy import Column, String, Boolean, ForeignKey, VARCHAR, TIMESTAMP, func
from sqlalchemy.dialects.postgresql import UUID
import uuid

class Customers(Base):  # class name should be PascalCase (see below)
    __tablename__ = 'customers'
    id         = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, index=True)
    first_name = Column(VARCHAR(100))
    last_name  = Column(VARCHAR(100))
    email      = Column(VARCHAR(200), unique=True, nullable=False)
    phone      = Column(VARCHAR(30))
    address    = Column(String)
    created_at = Column(TIMESTAMP(timezone=True), server_default=func.now())