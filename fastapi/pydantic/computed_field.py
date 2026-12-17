from pydantic import BaseModel, EmailStr, Field, computed_field
from typing import List, Dict, Optional, Annotated


class Patient(BaseModel):
  name : Annotated[str, Field(max_length = 50, title="Name of the Patient", description="Give name of the patient in less then 50 characters", examples=["xyz", "abc"])]
  age: int = Field(gt = 0, lt = 120)
  weight: float = Field(gt = 0)
  height: float = Field(gt = 0)

  @computed_field
  @property
  def calculate_bmi(self)-> float:
    bmi = round((self.weight/self.height**2), 2)

    return bmi

def patient_data_info(patient: Patient):
  print(patient.name)
  print(patient.age)
  print(patient.calculate_bmi)
  print("inserted")


patient_info = {'name': 'xyz', 'age': 65, 'weight': 77, 'height': 5}

patient1 = Patient(**patient_info)

patient_data_info(patient1)
