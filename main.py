
from fastapi import FastAPI , Path   # path is used for providing metadata , enhances the readability of fastapi docs by adding description , example 

from fastapi import HTTPException   # is done to change http status code during error , or if data not found it should responsd as error not found with status code as 404

import json

app = FastAPI()

def load_data(): 
    with open('patient.json' , 'r') as f : 
        data = json.load(f)

        return data

@app.get("/") # route define 
def hello():
    return {"message" : "Patient Management System"}



@app.get("/view")  # route made for viewing all the record of patients
def view():
    data = load_data()

    return data

@app.get("/patient/{patient_id}")   #route for acesssing data for a individual patient record

def view_patient(patient_id : str = Path(..., description= 'Id of patient in the database' , example= 'P001')) :
    # load all patients data

    data = load_data()

    if (patient_id in data) :
        return data[patient_id]
    # else :
        # return {'erorr : Patient not found '} bad as if u read docs , if a req is done , for pateint with id whose data isnt there it just responds as pateint not found but .. with default status code as 200/
    raise HTTPException(status_code= 404 , detail= 'Pateint not found')


