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

        self.gear_max_speeds = {
        1: 35,
        2: 55,
        3: 90,
        4: 125,
        5: 160,
        6: 200
        }

        self.gear_acceleration = {
        1: 0.45,
        2: 0.35,
        3: 0.25,
        4: 0.18,
        5: 0.13,
        6: 0.10
        }

    def get_vehicle_data(self):
        return self.vehicle

    def accelerate(self):

        if self.vehicle.is_accelerating:
            acceleration = self.gear_acceleration[self.vehicle.gear]

            max_speed = self.gear_max_speeds[self.vehicle.gear]

            self.vehicle.speed = min(
                max_speed,
                self.vehicle.speed + acceleration
    )

        elif self.vehicle.is_braking:
            self.vehicle.speed = max(0, self.vehicle.speed - 1)

        else:
            if self.vehicle.speed > 0:
                self.vehicle.speed = max(0, self.vehicle.speed - 0.1)

        self.calculate_rpm()


    def calculate_rpm(self):

        idle_rpm = 800
        max_rpm = 8000

        max_speed = self.gear_max_speeds[self.vehicle.gear]

        rpm_range = max_rpm - idle_rpm

        self.vehicle.rpm = int(
        idle_rpm + (self.vehicle.speed / max_speed) * rpm_range
    )


    def shift_up(self):

     if self.vehicle.gear < 6:

        if self.vehicle.rpm >= 3000 and self.vehicle.speed >= self.vehicle.gear * 10:

            self.vehicle.gear += 1


    def shift_down(self):

        if self.vehicle.gear > 1:

            self.vehicle.gear -= 1

            self.calculate_rpm()

            if self.vehicle.rpm > 8000:
                self.vehicle.gear += 1
                self.calculate_rpm()
        