from pydantic import BaseModel, EmailStr, Field
from typing import List, Dict, Optional

class Patient(BaseModel):
  name : str = Field(max_length=50)
  age: int = Field(gt = 0, lt = 120)
  weight: float = Field(gt = 0)
  email: Optional[EmailStr]
  married : bool = False
  allergies : Optional[List[str]] = None
  contact_number : Optional[Dict[str, str]] = None

def patient_data_info(patient: Patient):
  print(patient.name)
  print(patient.age)
  print(patient.weight)
  print("inserted")

def patient_update(patient: Patient):
  print(patient.name)
  print(patient.age)
  print(patient.weight)
  print(patient.contact_number["email"])
  print(patient.contact_number["phone"])
  print("Information Updated")



patient_info = {'name': 'xyz', 'age': 18, 'weight': 77, 'contact_number' : {'email': 'test@gmail.com', 'phone': '99999999'}}


patient1 = Patient(**patient_info)

patient_data_info(patient1)
patient_update(patient1)