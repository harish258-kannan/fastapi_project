from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, EmailStr
from typing import Optional

app = FastAPI()

# Temporary storage
doctors = []
patients = []

# Doctor Model
class Doctor(BaseModel):
    name: str
    specialization: str
    email: EmailStr
    is_active: Optional[bool] = True

# Patient Model
class Patient(BaseModel):
    name: str
    age: int
    phone: str

# Home API
@app.get("/")
def home():
    return {"message": "API Running Successfully"}

# Create Doctor
@app.post("/doctors")
def create_doctor(doctor: Doctor):
    doctor_id = len(doctors) + 1
    new_doctor = doctor.dict()
    new_doctor["id"] = doctor_id
    doctors.append(new_doctor)
    return new_doctor

# Get All Doctors
@app.get("/doctors")
def get_doctors():
    return doctors

# Get Doctor by ID
@app.get("/doctors/{doctor_id}")
def get_doctor(doctor_id: int):
    for doctor in doctors:
        if doctor["id"] == doctor_id:
            return doctor
    raise HTTPException(status_code=404, detail="Doctor not found")

# Create Patient
@app.post("/patients")
def create_patient(patient: Patient):
    if patient.age <= 0:
        raise HTTPException(status_code=400, detail="Age must be greater than 0")

    patient_id = len(patients) + 1
    new_patient = patient.dict()
    new_patient["id"] = patient_id
    patients.append(new_patient)
    return new_patient

# Get All Patients
@app.get("/patients")
def get_patients():
    return patients