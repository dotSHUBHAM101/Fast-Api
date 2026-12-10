
from fastapi import FastAPI , Path   # path is used for providing metadata , enhances the readability of fastapi docs by adding description , example 

from fastapi.responses import JSONResponse ## kuch last ke code ke liye 

from fastapi import HTTPException , Query  # is done to change http status code during error , or if data not found it should responsd as error not found with status code as 404


# PYDANTIC FOR POST REQUEST

from pydantic import BaseModel , Field , computed_field
from typing import Annotated , Literal # literal for provding of optional like male female etc in documenation

class Patient(BaseModel) :

    id :Annotated[str , Field(... , description= 'ID of the patient' , examples= ['P001'])] # for good readability
    name : Annotated[str , Field(... , description= 'Name of the pateint' , examples= ['Shubham Mishra'])]
    city : Annotated[str , Field(... , examples=['Delhi'])]
    age : Annotated[int , Field(... , gt = 0 , lt= 120 , description= 'Age of patient')]
    gender: Annotated[Literal['male', 'female', 'others'], Field(..., description='Gender of patient')]
    height :Annotated[float , Field(... , description= 'Height of pateint in Meteres.' , examples= ['179'])]
    weight : Annotated[float , Field(... , description= 'Weight of Pateient in Kg ' , examples=['80'])]

    @computed_field
    @property

    def bmi(self) -> float :
        bmi = round(self.weight / (self.height * self.height) , 2)
        return bmi

    
    @computed_field
    @property

    def verdict(self) -> str :
        if (self.bmi < 18.5 ):
            return 'underweight'
        elif self.bmi < 30 :
            return 'Normal wieght'
        else :
            return 'obese'

        # done then ig lets see 
        
import json

app = FastAPI()

def load_data(): 
    with open('patient.json' , 'r') as f : 
        data = json.load(f)

        return data

def save_data(data):  # fnc made to save new data provided by user
    with open('patient.json' ,'w') as f : 
        json.dump(data , f)

@app.get("/") # route define 
def hello():
    return {"message" : "Patient Management System"}



@app.get("/view")  # route made for viewing all the record of patients
def view():
    data = load_data()

    return data

@app.get("/patient/{patient_id}")   #route for acesssing data for a individual patient record

def view_patient(patient_id : str = Path(..., description= 'Patient id : ' , examples= 'P001')) :
    # load all patients data

    data = load_data()

    if (patient_id in data) :
        return data[patient_id]
    # else :
        # return {'erorr : Patient not found '} bad as if u read docs , if a req is done , for pateint with id whose data isnt there it just responds as pateint not found but .. with default status code as 200/
    raise HTTPException(status_code= 404 , detail= 'Enter correct patient_id')

@app.get('/sort')  # query parameter , done for providing optional key value to user , like sort , filer result

def sort_patient(sort_by : str = Query(... , description= "sort on basis of weight or bmi"), order: str = Query('asc' , description= 'sort in ascebding or desceinding order') ):

    valid_field = ['height' , 'weight' , 'bmi']

    if sort_by not in valid_field : 
        raise HTTPException(status_code= 400 , detail='invalid field choosen')

    if order not in ['asc' , 'desc'] : 
        raise HTTPException(status_code= 400 , detail='invalid order seleceted')

    data = load_data()

    sort_order = True if order == 'desc' else False

    sorted_data = sorted(data.values() , key = lambda x: x.get(sort_by , 0) , reverse=sort_order)

    return sorted_data


@app.post('/create')  # end point for adding a pateint data 
def create_patient(patient : Patient):

    # load existing data

    data = load_data()

    # check if pateint already avalibalbe

    if patient.id in data :
        raise HTTPException(status_code= 400 , detail= 'Patient already exists')

    # new pateint add to database
    data[patient.id] = patient.model_dump(exclude={'id'})

    # save into json file 
    save_data(data)

    return JSONResponse(status_code= 201 , content = {'message' : 'Pateint data added succesfully'})