
from fastapi import FastAPI

import json

app = FastAPI()

def load_data(): 
    with open('patient.json' , 'r') as f : 
        data = json.load(f)

        return data

@app.get("/") # route define 
def hello():
    return {"message" : "Patient Management System"}



@app.get("/view")
def view():
    data = load_data()

    return data