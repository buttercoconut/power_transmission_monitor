# routes/transmission_line.py
from fastapi import APIRouter, Depends, HTTPException
from typing import List
from ..models.transmission_line import TransmissionLineRead, TransmissionLineCreate
from ..services.load_calculation import process_batch

router = APIRouter(prefix="/transmission-lines", tags=["Transmission Lines"])

# In-memory store for demo purposes
_store: List[TransmissionLineRead] = []

@router.get("/", response_model=List[TransmissionLineRead])
async def get_lines():
    return _store

@router.post("/", response_model=TransmissionLineRead)
async def create_line(line: TransmissionLineCreate):
    new_line = TransmissionLineRead(**line.dict())
    _store.append(new_line)
    return new_line

# Endpoint to simulate real-time data processing
@router.post("/process", response_model=List[dict])
async def process_real_time(data: List[dict]):
    # Convert incoming dicts to RealTimeData objects
    from ..services.load_calculation import RealTimeData
    batch = [RealTimeData(**d) for d in data]
    return process_batch(batch)
