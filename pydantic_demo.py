from pydantic import BaseModel , EmailStr , AnyUrl , Field , field_validator , model_validator , computed_field
from typing import List , Dict , Optional

class Patient(BaseModel):

  name : str
  age :int = Field(gt = 18)
  weight : float = Field(gt = 0 , lt = 500) #filters or allows only ceratin data .. therby doing data validation
  height : float

  url : AnyUrl
  email : EmailStr 
  married :Optional[bool] = None # done cz not every detials is req and mandatory some are  optional as well

  allergies : List[str] = Field(max_length = 5) # synatx .. here will store list containing string values , cz we wanted to know wether each item in list str
  contact_details : Dict[str , str]

  @field_validator('email') # synatx of field validator 
  @classmethod
  def email_validator(cls , value): # value is the email in json so we have to check if thats a valid domain

    valid_domain = ['hdfc.com' , 'icic.com' , 'kiit.ac.in']

  # abc@gmail.com

    domain_name = value.split('@')[-1] #@ se split ho jayega, sentence split krega 

    if domain_name not in valid_domain :
      raise ValueError('Not a valid Domain')

    return value

  @field_validator('name')  # for showing name in caps lock
  @classmethod
  def transorm_name(cls , value):
    return value.upper()
  


  @model_validator(mode = 'after')  # test more then 1 value ex age , contact details

  def validate_emergency_contact(self) :
    if (self.age > 60 and 'emergency' not in self.contact_details) :
      raise ValueError('Patient with age > 60 , must have a emergency no')

    return self

  @computed_field
  @property
  def bmi(self) -> float :
      bmi = self.weight / (self.height **2)
      return bmi


def insert_patient_data(patient : Patient):
  print(patient.name)
  print(patient.age)
  print(patient.weight)
  print(patient.allergies)
  print(patient.married)
  print(patient.contact_details)
  print(patient.bmi)

  print('insertion done')

def update_patient_data(patient : Patient):
  print(patient.name)
  print(patient.age)
  print(patient.weight)
  print('insertion done')

patient_info = {     # json content
  'name' : 'shubham' ,
  'age' : 100 , 
  'weight' : 30.9,
  'height' : 1.8 ,
  'url' : 'https://developer.mozilla.org' ,
  'email' : 'abc@hdfc.com' , 

  # married isnt defined here in json still there isnt any eroor as it was a optional field

  'allergies' : ['pollen' , 'dust' , 'flowers'] ,

  'contact_details' : {
    'address' : 'Durga chowk mowa' , 
    'phone' : '9394039201' ,
    'emergency' : '20394769'
  }


}

patient1 = Patient(**patient_info) 

temp = patient1.model_dump_json() # will be exported as json format , the pydantic 

print(temp)

# temp = patient1.model_dump_json(include = ['name' , 'gender']) only includes name and gender as json inputs  


insert_patient_data(patient1)

update_patient_data(patient1)




