import time
import ctypes

from simulator import SimulatorDataSource

simulator = SimulatorDataSource()

print("Vehicle Diagnostics System Started!")
print("W: Accelerate | S: Brake | X: Exit")

while True:
    simulator.accelerate()

    previous_e = False
    previous_q = False

    w_pressed = ctypes.windll.user32.GetAsyncKeyState(0x57) & 0x8000
    s_pressed = ctypes.windll.user32.GetAsyncKeyState(0x53) & 0x8000
    x_pressed = ctypes.windll.user32.GetAsyncKeyState(0x58) & 0x8000
    e_pressed = bool(ctypes.windll.user32.GetAsyncKeyState(0x45) & 0x8000)
    q_pressed = bool(ctypes.windll.user32.GetAsyncKeyState(0x51) & 0x8000)

    if e_pressed and not previous_e:
        simulator.shift_up()

    if q_pressed and not previous_q:
        simulator.shift_down()

    previous_e = e_pressed
    previous_q = q_pressed

    vehicle = simulator.get_vehicle_data()

    vehicle.is_accelerating = bool(w_pressed)
    vehicle.is_braking = bool(s_pressed)

    simulator.accelerate()


    print("--------------------")
    print("Vehicle:", vehicle.make)
    print("RPM:", vehicle.rpm)
    print("Speed:", vehicle.speed)
    print("Gear:", vehicle.gear)
    print("Fuel:", vehicle.fuel_level)
    print("Temperature:", vehicle.temperature)

    if x_pressed:
        break

    time.sleep(0.1)

print("\nSimulator stopped.")
    