from typing import Annotated
from sqlalchemy.orm import Session
from sqlalchemy import select
from starlette import status
from database_connection import SessionLocal, Base
from pydantic import BaseModel, Field
from fastapi import FastAPI, Depends,HTTPException,APIRouter, Path,Query,status
from pydantic import BaseModel, Field
from models import Users
import uuid

router = APIRouter(
    prefix = '/users',
    tags = ['users'])

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
db_dependency = Annotated[Session,Depends(get_db)]

@router.get("/")
async def read_users(users,db:db_dependency):
    return db.query(Users).all