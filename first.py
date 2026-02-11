import time
import random

# Initial Values
altitude = 0
speed = 0
battery = 100.0
latitude = 17.3850
longitude = 78.4867

print("\n===== DRONE TELEMETRY SIMULATION STARTED =====\n")

for second in range(1, 31):

    # ----- Mission Logic -----
    if second <= 5:
        state = "TAKEOFF"
        altitude += 20
        speed = 15

    elif second <= 15:
        state = "CRUISE"
        altitude += random.uniform(-2, 2)
        speed = 28

    elif second <= 25:
        state = "SURVEILLANCE"
        altitude += random.uniform(-1, 1)
        speed = 12

    else:
        state = "LANDING"
        altitude -= 18
        speed = 8

    # GPS Simulation
    latitude += 0.0001
    longitude += 0.0001

    # Battery Drain
    battery -= speed * 0.05

    # ----- Display Telemetry -----
    print(f"Time: {second} sec")
    print(f"State: {state}")
    print(f"Altitude: {round(altitude,2)} m")
    print(f"Speed: {speed} m/s")
    print(f"Battery: {round(battery,2)} %")
    print(f"GPS Coordinates: ({round(latitude,6)}, {round(longitude,6)})")
    print("--------------------------------------")

    time.sleep(1)

print("\n===== SIMULATION COMPLETED =====")