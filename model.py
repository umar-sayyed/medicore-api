from sqlalchemy import create_engine,Column,Integer,String,CheckConstraint
from sqlalchemy.orm import sessionmaker,declarative_base


# database connection setup
engine=create_engine("sqlite:///instance/patients.db",connect_args={"check_same_thread":False})
Session_Local=sessionmaker(autoflush=False,autocommit=False,bind=engine)
Base=declarative_base()


# defining table for db
class User(Base):
    __tablename__="Patients"

    id=Column(Integer,primary_key=True,index=True)
    name=Column(String,nullable=False)
    email=Column(String,nullable=False,unique=True)
    Age=Column(Integer,CheckConstraint("age>0"),nullable=False)



Base.metadata.create_all(engine) # creating table


# Database Session Dependency --> creating sesion of db 
def get_db():
    db=Session_Local() #create

    try:
        yield db   # provide db session to api
    finally:
        db.close() # close session