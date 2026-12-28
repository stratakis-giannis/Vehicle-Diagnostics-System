from vehicle_data import VehicleData

class SimulatorDataSource:

    def __init__(self):
        self.vehicle = VehicleData(
            "Honda",
            800,
            0,
            1,
            50,
            90
        )

    def get_vehicle_data(self):
        return self.vehicle

    def accelerate(self):

        if self.vehicle.is_accelerating and self.vehicle.rpm <8000:
            self.vehicle.speed += 0.5
            self.vehicle.rpm += 100

        elif self.vehicle.is_braking:
            self.vehicle.speed = max(0, self.vehicle.speed - 1)
            self.vehicle.rpm = max(800, self.vehicle.rpm - 150)

        else:
            if self.vehicle.speed > 0:
                self.vehicle.speed = max(0, self.vehicle.speed - 0.1)
                self.vehicle.rpm = max(800, self.vehicle.rpm - 20)


    def shift_up(self):

        if self.vehicle.gear < 6:

            if self.vehicle.rpm >= 3000 and self.vehicle.speed >= self.vehicle.gear * 10:

                self.vehicle.gear += 1
                self.vehicle.rpm = max(1000, self.vehicle.rpm - 1500)


    def shift_down(self):

        if self.vehicle.gear > 1:

            new_rpm = self.vehicle.rpm + 1500

            if new_rpm <= 8000:
                self.vehicle.gear -= 1
                self.vehicle.rpm = new_rpm
        