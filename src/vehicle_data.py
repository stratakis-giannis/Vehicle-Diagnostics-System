class VehicleData:
    def __init__(self, make, rpm, speed, gear, fuel_level, temperature, ):
        self.make = make
        self.rpm = rpm
        self.speed = speed
        self.gear = gear
        self.fuel_level = fuel_level
        self.temperature = temperature
        
        self.is_accelerating = False
        self.is_braking = False
