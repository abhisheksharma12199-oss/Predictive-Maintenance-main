
ALERT_THRESHOLD = 0.7

def check_alert(probability):
    if probability >= ALERT_THRESHOLD:
        return "HIGH RISK"
    return "NORMAL"


test_values = [0.15, 0.45, 0.69, 0.70, 0.85, 0.95]

print("ALERT SYSTEM TEST")
print("-" * 40)

for probability in test_values:
    status = check_alert(probability)

    print(
        f"Probability: {probability:.0%} | Status: {status}"
    )

    if status == "HIGH RISK":
        print("ALERT: Machine failure risk detected!")
