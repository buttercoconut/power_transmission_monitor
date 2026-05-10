# services/load_calculation.py
from typing import List
from datetime import datetime

# Simulated real-time data stream
class RealTimeData:
    def __init__(self, voltage: float, current: float):
        self.voltage = voltage
        self.current = current
        self.timestamp = datetime.utcnow()

# Core logic: calculate load and detect overload

def calculate_load(voltage_kv: float, current_a: float) -> float:
    """Calculate load percentage based on voltage and current.
    For simplicity, assume nominal voltage is 110kV and nominal current is 1000A.
    """
    nominal_voltage = 110.0
    nominal_current = 1000.0
    apparent_power = voltage_kv * current_a
    nominal_power = nominal_voltage * nominal_current
    load_percent = (apparent_power / nominal_power) * 100
    return load_percent


def detect_overload(load_percent: float, threshold: float = 90.0) -> bool:
    """Return True if load exceeds threshold."""
    return load_percent > threshold

# Example function to process a batch of real-time data

def process_batch(data_batch: List[RealTimeData]):
    results = []
    for data in data_batch:
        load = calculate_load(data.voltage, data.current)
        overload = detect_overload(load)
        results.append({
            "timestamp": data.timestamp,
            "voltage": data.voltage,
            "current": data.current,
            "load_percent": load,
            "overload": overload,
        })
    return results
