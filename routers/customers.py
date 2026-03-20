from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy import select
from starlette import status
from database_connection import SessionLocal, Base
from pydantic import BaseModel, Field
from fastapi import FastAPI, Depends,HTTPException,APIRouter, Path,Query,status
from pydantic import BaseModel, Field
from models import Customers
import uuid

router = APIRouter(
    prefix = '/customers',
    tags = ['customers'])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
db_dependency = Annotated[Session,Depends(get_db)]

class CustomerCreate(BaseModel):
    first_name : str = Field(max_length=100)
    last_name : str = Field(max_length=100)
    email : str = Field(max_length=200)
    phone : str = Field(max_length=10)
    address : str

class CustomerResponse(CustomerCreate):
    id: uuid.UUID
    class Config:
        from_attributes = True
     
@router.get("/")
async def read_customers(db:db_dependency, response_model=CustomerResponse):
    return db.query(Customers).all()

@router.post("/",response_model=CustomerResponse)
async def create_customer(db:db_dependency, customer:CustomerCreate):
    db_customer = Customers(**customer.model_dump())
    db.add(db_customer)
    db.commit()
    db.refresh(db_customer)
    return db_customer

@router.put("/update/{customer_id}", response_model=CustomerResponse)
async def update_customer(customer_id:uuid.UUID,customer:CustomerCreate, db:db_dependency):
    customer_edit=db.query(Customers).filter(Customers.id==customer_id).first()
    
    customer_edit.first_name = customer.first_name
    customer_edit.last_name  = customer.last_name
    customer_edit.email      = customer.email
    customer_edit.phone      = customer.phone
    customer_edit.address    = customer.address
    
    db.commit()
    db.refresh(customer_edit)
    return customer_edit

@router.delete("/{customer_id}")
async def delete_customer(db:db_dependency,customer_id:uuid.UUID):
    customer_to_delete = db.query(Customers).filter(Customers.id==customer_id).first()
    db.query(Customers).filter()
    db.query(Customers).filter().delete()
    db.commit()