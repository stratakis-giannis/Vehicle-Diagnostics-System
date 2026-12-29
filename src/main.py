
import sys
import time
import ctypes

from simulator import SimulatorDataSource
from ui.dashboard import Dashboard


def run_terminal(simulator):

    print("Vehicle Diagnostics System Started!")
    print("W: Accelerate | S: Brake | X: Exit")

    previous_e = False
    previous_q = False

    while True:

        w_pressed = bool(ctypes.windll.user32.GetAsyncKeyState(0x57) & 0x8000)
        s_pressed = bool(ctypes.windll.user32.GetAsyncKeyState(0x53) & 0x8000)
        x_pressed = bool(ctypes.windll.user32.GetAsyncKeyState(0x58) & 0x8000)
        e_pressed = bool(ctypes.windll.user32.GetAsyncKeyState(0x45) & 0x8000)
        q_pressed = bool(ctypes.windll.user32.GetAsyncKeyState(0x51) & 0x8000)

        if e_pressed and not previous_e:
            simulator.shift_up()

        if q_pressed and not previous_q:
            simulator.shift_down()

        previous_e = e_pressed
        previous_q = q_pressed

        vehicle = simulator.get_vehicle_data()

        vehicle.is_accelerating = w_pressed
        vehicle.is_braking = s_pressed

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

    print("\nSimulator stopped!")


def run_dashboard(simulator):
    Dashboard(simulator)


if __name__ == "__main__":

    simulator = SimulatorDataSource()

    if "--ui" in sys.argv:
        run_dashboard(simulator)

    else:
        run_terminal(simulator)
