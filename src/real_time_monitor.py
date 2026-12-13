
from webhook_alert import send_alert
import time
import csv
import joblib
import pandas as pd

from pathlib import Path
from data_simulator import generate_sensor_reading
from data_quality import validate_sensor_data

# Project paths
project_dir = Path(__file__).resolve().parent.parent

model_path = project_dir / "models" / "random_forest.pkl"

log_dir = project_dir / "logs"
log_dir.mkdir(parents=True, exist_ok=True)

log_file = log_dir / "sensor_logs.csv"
error_file = log_dir / "data_quality_errors.csv"

# Load ML model
model = joblib.load(model_path)

features = [
    "Type",
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

columns = [
    "timestamp",
    *features,
    "failure_probability",
    "machine_status"
]

# Create CSV headers
if not log_file.exists():
    with open(log_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=columns)
        writer.writeheader()

if not error_file.exists():
    with open(error_file, "w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["timestamp", "errors"])

print("REAL-TIME PREDICTIVE MAINTENANCE STARTED")

try:
    while True:

        reading = generate_sensor_reading()

        # Validate sensor data
        is_valid, errors = validate_sensor_data(reading)

        if not is_valid:

            print("\nINVALID SENSOR DATA - REJECTED")

            with open(error_file, "a", newline="", encoding="utf-8") as file:
                writer = csv.writer(file)
                writer.writerow([
                    reading.get("timestamp", ""),
                    "; ".join(errors)
                ])

            time.sleep(2)
            continue

        # Prepare model input
        input_data = pd.DataFrame(
            [[reading[f] for f in features]],
            columns=features
        )

        # Predict failure probability
        probability = model.predict_proba(input_data)[0][1]

        status = "HIGH RISK" if probability >= 0.7 else "NORMAL"

        # Save valid prediction
        log_entry = {
            **reading,
            "failure_probability": round(probability, 4),
            "machine_status": status
        }

        with open(log_file, "a", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=columns)
            writer.writerow(log_entry)

        print("\nSensor Reading:", reading)
        print(f"Failure Probability: {probability:.2%}")
        print("Machine Status:", status)

        if status == "HIGH RISK":
            print("ALERT: HIGH FAILURE RISK!")
            send_alert(float(probability), reading)

        time.sleep(2)

except KeyboardInterrupt:
    print("\nMonitoring stopped.")
