from fastapi import FastAPI
from backend.database import (
    get_all_farmers,
    add_farmer
)

app = FastAPI()

@app.get("/")
def home():
    return {"message": "RythuMitra AI Backend Running"}

@app.get("/farmers")
def farmers():
    return get_all_farmers()

@app.post("/farmers")
def create_farmer(
    name: str,
    district: str,
    crop: str,
    phone: str
):
    add_farmer(name, district, crop, phone)

    return {
        "message": "Farmer Added Successfully"
    }