import pandas as pd
from pathlib import Path

project_dir = Path(__file__).resolve().parent.parent

dataset_path = project_dir / "data.csv"
logs_path = project_dir / "logs" / "sensor_logs.csv"

SENSOR_COLUMNS = [
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

# Load historical dataset
historical_data = pd.read_csv(dataset_path)

# Calculate historical baseline
baseline_mean = historical_data[SENSOR_COLUMNS].mean()
baseline_std = historical_data[SENSOR_COLUMNS].std()

# Load real-time sensor logs
if not logs_path.exists():
    print("No sensor logs found.")
    raise SystemExit

live_data = pd.read_csv(logs_path)

if len(live_data) < 5:
    print("Need at least 5 sensor readings.")
    raise SystemExit

# Use latest 5 readings
recent_data = live_data[SENSOR_COLUMNS].tail(5)

print("SENSOR DRIFT DETECTION")
print("-" * 40)

drift_detected = False

for column in SENSOR_COLUMNS:

    recent_mean = recent_data[column].mean()
    deviation = abs(recent_mean - baseline_mean[column])

    threshold = 3 * baseline_std[column]

    if deviation > threshold:
        print(f"DRIFT DETECTED: {column}")
        drift_detected = True
    else:
        print(f"NORMAL: {column}")

if not drift_detected:
    print("\nNo significant sensor drift detected.")