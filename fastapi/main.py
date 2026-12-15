from fastapi import FastAPI, Path, HTTPException
import json
app = FastAPI()

def loadData():
  with open("patients.json", "r") as f:
    data = json.load(f)
  return data
    
@app.get('/')
def hello():
  return {'message': "Patient Management System API"}


@app.get('/about')
def about():
  return {'about': 'A fully functional API to manage your patient data'}

@app.get('/view')
def view():
  data = loadData()
  return data

@app.get('/patient/{patient_id}')
def patient_detail(
    patient_id: str = Path(..., description='Patient from the database', example="P001")
):
    # Load all patients
    data = loadData()

    if patient_id in data:
        return data[patient_id]

    raise HTTPException(
        status_code=404,
        detail={"error": "NotFound", "message": f"Patient '{patient_id}' does not exist"}
    )