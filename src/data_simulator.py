
import time
import random
from datetime import datetime

def generate_sensor_reading():

    reading = {
        "timestamp": datetime.now().isoformat(),
        "Type": random.choice(["L", "M", "H"]),
        "Air temperature [K]": round(random.uniform(298, 303), 2),
        "Process temperature [K]": round(random.uniform(308, 313), 2),
        "Rotational speed [rpm]": random.randint(1200, 1800),
        "Torque [Nm]": round(random.uniform(25, 65), 2),
        "Tool wear [min]": random.randint(0, 250)
    }

    return reading


if __name__ == "__main__":

    print("Real-Time Sensor Simulation Started")

    while True:
        sensor_data = generate_sensor_reading()

        print(sensor_data)

        time.sleep(2)
