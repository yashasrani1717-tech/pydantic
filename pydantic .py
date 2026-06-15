from pydantic import BaseModel,Field
from typing import Optional
class Patient(BaseModel):
    name: str
    age: int=Field(gt=0)
    weight: float
    married: bool=False
   # allergies: list[str]
    allergies:Optional[list[str]]=None
    contact_details: dict[str, str]

def insert_patient_data(patient: Patient):
    print("Name:", patient.name)
    print("Age:", patient.age)
    print("Weight:", patient.weight)
    print("Married:", patient.married)
    print("Allergies:", patient.allergies)
    print("Contact Details:", patient.contact_details)

patient_info = {
    "name": "Yash",
    "age": -32,
    "weight": 70.5,
     
    "allergies": [
        "Dust",
        "Pollen",
        "Milk"
    ],
    "contact_details": {
        "phone": "9876543210",
        "email": "yash@gmail.com",
        "city": "Bangalore"
    }
}

patient1 = Patient(**patient_info)

insert_patient_data(patient1)
  