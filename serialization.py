from pydantic import BaseModel
'''Serialization is the process of converting a Python object into a transferable format like:

JSON (most common in APIs )
dict
string / bytes

 So it can be:

sent over network (API request/response)
stored in database
saved in a file'''
class Address(BaseModel):
    city: str
    pincode: int


class Patient(BaseModel):
    name: str
    age: int
    address: Address

patient = Patient(
    name="Yash",
    age=23,
    address={
        "city": "Bangalore",
        "pincode": 560001
    }
)
-
dict_data = patient.model_dump()
print("DICT OUTPUT:")
print(dict_data)

json_data = patient.model_dump_json()
print("\nJSON OUTPUT:")
print(json_data)