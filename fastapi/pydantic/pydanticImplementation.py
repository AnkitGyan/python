from pydantic import BaseModel, EmailStr, Field, AnyUrl, field_validator
from typing import List, Dict, Optional, Annotated

class Patient(BaseModel):
  name : Annotated[str, Field(max_length = 50, title="Name of the Patient", description="Give name of the patient in less then 50 characters", examples=["xyz", "abc"])]
  age: int = Field(gt = 0, lt = 120)
  weight: float = Field(gt = 0)
  email: Optional[EmailStr] = None
  linkedin_url : AnyUrl
  married : Annotated[bool, Field(default=None, description="Is the patient married or not")]
  allergies : Optional[List[str]] = None
  contact_number : Optional[Dict[str, str]] = None

  @field_validator('email')
  @classmethod
  def email_validator(cls, value):
    valid_domains = ['hdfc.com','icici.com']
    #abc@gmail.com
    domain_name = value.split("@")[-1]

    if domain_name not in valid_domains:
      raise ValueError("not a valid Domain")

    return value

  @field_validator('name')
  @classmethod
  def upperCase_name(cls, value):
    return value.upper()

def patient_data_info(patient: Patient):
  print(patient.name)
  print(patient.age)
  print(patient.weight)
  print("inserted")

def patient_update(patient: Patient):
  print(patient.name)
  print(patient.age)
  print(patient.weight)
  print(patient.linkedin_url)
  print(patient.contact_number["email"])
  print(patient.contact_number["phone"])
  print("Information Updated")



patient_info = {'name': 'xyz', 'age': 18, 'weight': 77, 'email': 'abc@icici.com', 'linkedin_url': 'https://linkedin.com/123', 'contact_number' : {'email': 'test@gmail.com', 'phone': '99999999'}}


patient1 = Patient(**patient_info)

patient_data_info(patient1)
patient_update(patient1)