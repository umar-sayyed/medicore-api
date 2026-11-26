from fastapi import FastAPI,HTTPException,Depends
from sqlalchemy.orm import sessionmaker,Session

from pydantic import BaseModel,EmailStr,Field,computed_field,ConfigDict
from typing import Optional,Literal,List,Dict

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
        return round((self.weight/(self.height**2))*10000,2)



class PatientResponse(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str
    age: int
    gender: str
    address: str
    height: float
    weight: float
    medical_condition: Optional[str] = None
    bmi: float

    model_config = ConfigDict(from_attributes=True)


# API_routes

app=FastAPI(title="CRUD using FastAPI and sqlite ")

@app.get('/',include_in_schema=False)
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

@app.put('/api/update/{patient_id}',status_code=200)
def update_patient(patient_id:int,patient:PatientCreate,db:Session=Depends(get_db)):
    user=db.query(User).filter(User.id==patient_id).first()

    if not user:
        raise HTTPException(status_code=404,detail=f"Patient with {patient_id} ID, not Found")

    user.name=patient.name
    user.email=patient.email
    user.phone=patient.phone
    user.age=patient.age
    user.gender=patient.gender
    user.address=patient.address
    user.height=patient.height
    user.weight=patient.weight
    user.bmi=patient.bmi
    user.medical_condition=patient.medical_condition

    #  instead of above manual update we can use the below logic
    ''' 
    
        for key, value in patient.model_dump().items():
            setattr(user, key, value) 
        
        '''


    db.commit()
    db.refresh(user)


    return {
            "message":"Patient Updated",
            "patient":user
            }

# 4)delete

@app.delete('/api/delete/{patient_id}')
def delete_patient(patient_id:int,db:Session=Depends(get_db)):
    patient=db.query(User).filter(User.id==patient_id).first()

    if not patient:
        raise HTTPException(status_code=404,detail="Patient doesnot Exist")
    
    db.delete(patient)
    db.commit()
    return {"message":"Patient Deleted"}


# 5) display all patients

@app.get("/api/all_patients",response_model=List[PatientResponse])
def all_patients(db:Session=Depends(get_db)):
    patients=db.query(User).all()

    if not patients:
        raise HTTPException(status_code=404,detail="No Patient Exist in Record")

    return (patients)
