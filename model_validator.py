from pydantic import BaseModel, EmailStr, field_validator, model_validator
from typing import Optional


class Address(BaseModel):
    city: str
    state: str
    pincode: int


class Patient(BaseModel):
    name: str
    age: int
    email: EmailStr
    weight: float
    married: bool = False

    allergies: Optional[list[str]] = None
    contact_details: dict[str, str]

    address: Address

   

    
    @model_validator(mode="after")
    def check_patient_rules(self):

      
        if self.age < 18 and self.married:
            raise ValueError("Minor cannot be married")

        if self.allergies is not None and len(self.allergies) > 5:
            raise ValueError("Too many allergies recorded")

        if self.weight > 120:
            raise ValueError("Patient weight too high for normal record")

        return self

def insert_patient(patient: Patient):
    print("\n--- PATIENT DATA ---")
    print("Name:", patient.name)
    print("Age:", patient.age)
    print("Email:", patient.email)
    print("Weight:", patient.weight)
    print("Married:", patient.married)
    print("Allergies:", patient.allergies)
    print("Contact:", patient.contact_details)
    print("Address:", patient.address)


# -------------------------
# INPUT DATA
# -------------------------

patient_info = {
    "name": "yash",
    "age": 23,
    "email": "yash@hdfc.com",
    "weight": 70.5,
    "married": False,
    "allergies": ["Dust", "Pollen"],
    "contact_details": {
        "phone": "9876543210",
        "city": "Bangalore"
    },
    "address": {
        "city": "Bangalore",
        "state": "Karnataka",
        "pincode": 560001
    }
}

# -------------------------
# CREATE OBJECT
# -------------------------

patient1 = Patient(**patient_info)

insert_patient(patient1)