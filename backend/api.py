from contextlib import asynccontextmanager

from fastapi import FastAPI
from pydantic import BaseModel

from backend.database import (
    get_all_farmers,
    add_farmer,
    initialize_database,
)


class FarmerCreate(BaseModel):
    name: str
    district: str
    crop: str
    phone: str


@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_database()
    yield


app = FastAPI(lifespan=lifespan)

@app.get("/")
def home():
    return {"message": "RythuMitra AI Backend Running"}

@app.get("/farmers")
def farmers():
    return get_all_farmers()

@app.post("/farmers")
def create_farmer(farmer: FarmerCreate):
    farmer_id = add_farmer(
        farmer.name,
        farmer.district,
        farmer.crop,
        farmer.phone,
    )

    return {
        "message": "Farmer Added Successfully",
        "id": farmer_id,
    }
