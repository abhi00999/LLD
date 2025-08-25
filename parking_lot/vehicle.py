from vehicle_size import VehicleSize
from abc import ABC, abstractmethod

class Vehicle(ABC):
    def __init__(self, license_number: str, size: VehicleSize):
        self.license_number = license_number
        self.size = size