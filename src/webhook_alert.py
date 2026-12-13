
import json
import os
import urllib.request

WEBHOOK_URL = os.getenv("WEBHOOK_URL")


def send_alert(probability, sensor_data):

    if not WEBHOOK_URL:
        print("WEBHOOK ERROR: WEBHOOK_URL not configured")
        return

    payload = {
        "alert": "HIGH FAILURE RISK",
        "failure_probability": round(probability, 4),
        "threshold": 0.70,
        "machine_status": "HIGH RISK",
        "sensor_data": sensor_data
    }

    data = json.dumps(payload).encode("utf-8")

    request = urllib.request.Request(
        WEBHOOK_URL,
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            print("WEBHOOK ALERT SENT:", response.status)

    except Exception as error:
        print("WEBHOOK ERROR:", error)
