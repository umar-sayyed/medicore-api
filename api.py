from fastapi import FastAPI,HTTPException,Depends
from sqlalchemy.orm import sessionmaker,Session

from pydantic import BaseModel,EmailStr
from typing import Optional,List

from model import *

# pydantic models
class UserCreate(BaseModel):

    name:str
    email:EmailStr
    Age:int


class UserResponse(BaseModel):
    id:int
    name:str
    email:EmailStr
    Age:int

    class Config:
        from_attributes=True



app=FastAPI(title="CRUD using FastAPI and sqlite ")

# API_routes


@app.get('/')
def home():
    return {"Message":"Performing CRUD Operations using FastAPI on sqlite Database using sqlalchemy"}

@app.get('/api/get_patient/{patient_id}',response_model=UserResponse)
def get_patient(patient_id:int,db:Session=Depends(get_db)):
    pass




