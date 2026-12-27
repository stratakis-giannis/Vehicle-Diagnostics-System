from vehicle_data import VehicleData

class SimulatorDataSource:

    def __init__(self):
        self.vehicle = VehicleData(
            "Honda",
            1000,
            0,
            1,
            50,
            90
        )

    def get_vehicle_data(self):
        return self.vehicle

    def accelerate(self):
        if (self.vehicle.rpm > 4500 and self.vehicle.gear < 6):
            self.vehicle.gear += 1
            self.vehicle.rpm = 1500
        elif (self.vehicle.rpm < 7000):
            self.vehicle.speed += 1
            self.vehicle.rpm += 150
        