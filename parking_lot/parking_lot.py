from level import Level
from vehicle import VehicleType
from typing import List

class ParkingLot:
    __instance = None

    @staticmethod
    def get_instance():
        if not ParkingLot.__instance:
            ParkingLot.__instance = ParkingLot()
        return ParkingLot.__instance

    def __init__(self):
        if ParkingLot.__instance:
            raise Exception("This class is a singleton")
        self.levels = List[Level]
    
    def add_level(self, level: Level):
        self.levels.append(level)
    
    def park_vehicle(self, vehicle: VehicleType):
        ...
    
    