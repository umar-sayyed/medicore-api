from fastapi import FastAPI,HTTPException,Depends
from sqlalchemy.orm import sessionmaker,Session

from pydantic import BaseModel,EmailStr,Field,computed_field,ConfigDict
from typing import Optional,Literal

from model import *

# pydantic models
class PatientCreate(BaseModel):

    name:str=Field(...,min_length=2,max_length=100)
    email:EmailStr
    phone: str = Field(pattern=r"^[0-9]{10}$")
    age:int=Field(ge=0,le=150)
    gender:Literal['Male','Female','Other']
    address:str
    height:float=Field(gt=0,description="Height in cm")
    weight:float=Field(gt=0,description="Weight in kg")
    medical_condition: Optional[str] = None

    @computed_field
    @property
    def bmi(self) ->float :
        return (self.weight/(self.height**2))*10000


class PatientResponse(PatientCreate):
    id:int
    
    model_config = ConfigDict(from_attributes=True)


# API_routes

app=FastAPI(title="CRUD using FastAPI and sqlite ")

@app.get('/')
def home():
    return {"Message":"Performing CRUD Operations using FastAPI on sqlite Database using sqlalchemy"}

# 1)read/retrive
@app.get('/api/get_patient/{patient_id}',response_model=PatientResponse)
def get_patient(patient_id:int,db:Session=Depends(get_db)):
    user=(db.query(User).filter(User.id==patient_id).first())

    if not user:
        raise HTTPException(status_code=404,detail="Patient Not Found")
    return user

# 2)create
@app.post('/api/add_patient',response_model=PatientResponse)
def add_patient(patient:PatientCreate,db:Session=Depends(get_db)):

    if (db.query(User).filter(User.email==patient.email).first()):
        raise HTTPException(status_code=404,detail="User Already Exist")

    new_patient=User(**patient.model_dump())
    db.add(new_patient)
    db.commit()
    db.refresh(new_patient)

    return new_patient

# 3)update
# 4)delete




