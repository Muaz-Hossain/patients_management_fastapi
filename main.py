from fastapi import FastAPI,Path,HTTPException, Query
from fastapi.responses import JSONResponse
from pydantic import BaseModel, Field, computed_field
from typing import Annotated,Literal,Optional
import json

app = FastAPI()

class Patient(BaseModel):

    id:Annotated[str, Field(..., description="inter your id",examples=["P001"])]
    name :Annotated[str,Field(...,description='enter your name',examples=['muaz'])]
    city:Annotated[str, Field(...,description='enter your city')]
    age :Annotated[int, Field(...,gt=0,lt=100,description='inter your age')]
    gender :Annotated[Literal['male', 'female','other'], Field(...,description='inter gener')]
    height :Annotated[float, Field(..., gt=0)]
    weight :Annotated[float, Field(..., gt=0)]

    @computed_field
    @property
    def bmi(self) -> float:
        bmi = round(self.weight/(self.height**2),2)
        return bmi
    @computed_field
    @property
    def verdict(self)-> str:
        if self.bmi < 18.5:
            return "underweight"
        elif self.bmi <25:
            return'normal'
        elif self.bmi <30:
            return 'overweight'
        else:
            return'obese'

class Patientupdate(BaseModel):

    id:Annotated[Optional[str],Field(default=None)]
    name :Annotated[Optional[str],Field(default=None)]
    city:Annotated[Optional[str], Field(default=None)]
    age :Annotated[Optional[int], Field(default=None,gt=0)]
    gender :Annotated[Optional[Literal['male', 'female','other']], Field(default=None)]
    height :Annotated[Optional[float], Field(default=None, gt=0)]
    weight :Annotated[Optional[float], Field(default=None,gt=0)]



def load_data():
    with open('patients.json', 'r') as f:
        data=json.load(f)
    return data
def save_data(data):
    with open("patients.json", 'w') as f:
        json.dump(data, f)
@app.get("/")
def home():
    return{'message':'Patients Management API is running'}



@app.get('/view')

def view():
    data=load_data()
    return data

@app.get("/patient/{patient_id}")
def view_patient(patient_id: str=Path(...,description='enter patiant id', examples='P001')):
    data = load_data()

    if patient_id in data:
        return data[patient_id]
    raise HTTPException(status_code=404, detail='patient not found')

@app.get('/sort')
def sort_patient(sort_by: str = Query(..., description='sortby',),order:str = Query('asc',description='sort in asc or desc')):

    valid_field = ['height', 'weight','bmi']
    if sort_by not in valid_field:
        raise HTTPException(status_code=400, detail=(f'invalid field{valid_field}'))
    if order not in ['asc','desc']:
        raise HTTPException(status_code=400, detail='select order')

    data = load_data()

    sorted_data = sorted(data.values(), key=lambda x: x.get(sort_by,0), reverse=(order == 'desc'))

    return sorted_data

@app.post('/create')
def create_patient(patient:Patient):

    data = load_data()

    if patient.id in data:
        raise HTTPException(status_code=400,detail='patient alredy exists')

    data[patient.id]= patient.model_dump(exclude={'id'})

    save_data(data)

    return JSONResponse(status_code=201, content={'message':'patient add successfully'})
        
@app.put('/edit/{patient_id}')
def update_patient(patient_id:str, patient_update:Patientupdate):
    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail='patient not found')
    existing_info = data[patient_id]

    update_info = patient_update.model_dump(exclude_unset=True)

    for key, value in update_info.items():
        existing_info[key]=value

    existing_info['id']=patient_id

    patient_pydantic_obj = Patient(**existing_info)

    existing_info = patient_pydantic_obj.model_dump(exclude={'id'})

    data[patient_id] = existing_info

    save_data(data)

    return JSONResponse(status_code=200, content={'message':'Patient Update Succcessfull'})


@app.delete('/delete/{patient_id}')
def delete_patient(patient_id:str):

    data = load_data()

    if patient_id not in data:
        raise HTTPException(status_code=404, detail='patient not found')
    del data[patient_id]

    save_data(data)
    return JSONResponse(status_code=200, content={'message' :'Patient Delete Successfully'})


