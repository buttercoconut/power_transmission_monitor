# models/transmission_line.py
from pydantic import BaseModel
from typing import Optional

class TransmissionLineBase(BaseModel):
    id: int
    name: str
    voltage_kv: float
    current_a: float
    load_percent: float
    temperature_c: float
    status: str

class TransmissionLineCreate(TransmissionLineBase):
    pass

class TransmissionLineRead(TransmissionLineBase):
    pass
