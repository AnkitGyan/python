from pydantic import BaseModel

class Patient(BaseModel):
  name : str
  age: int

def patient_data_info(patient: Patient):
  print(patient.name)
  print(patient.age)
  print("inserted")
  

patient_info = {'name': 'xyz', 'age': 18}


patient1 = Patient(**patient_info)

patient_data_info(patient1)