from simulator import SimulatorDataSource
import time

simulator = SimulatorDataSource()

print("Vehicle Diagnostics System Started!")

while True:
    simulator.accelerate()

    vehicle = simulator.get_vehicle_data()

    print("--------------------")
    print("Vehicle:", vehicle.make)
    print("RPM:", vehicle.rpm)
    print("Speed:", vehicle.speed)
    print("Gear:", vehicle.gear)
    print("Fuel:", vehicle.fuel_level)
    print("Temperature:", vehicle.temperature)
    time.sleep(1)
    