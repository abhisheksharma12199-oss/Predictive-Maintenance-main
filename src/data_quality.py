import math

REQUIRED_FIELDS = [
    "Type",
    "Air temperature [K]",
    "Process temperature [K]",
    "Rotational speed [rpm]",
    "Torque [Nm]",
    "Tool wear [min]"
]

VALID_RANGES = {
    "Air temperature [K]": (295, 305),
    "Process temperature [K]": (305, 315),
    "Rotational speed [rpm]": (1000, 3000),
    "Torque [Nm]": (0, 80),
    "Tool wear [min]": (0, 250)
}


def validate_sensor_data(reading):

    errors = []

    # Missing value check
    for field in REQUIRED_FIELDS:
        if field not in reading or reading[field] is None:
            errors.append(f"Missing value: {field}")

    if errors:
        return False, errors

    # Machine type validation
    if reading["Type"] not in ["L", "M", "H"]:
        errors.append("Invalid machine Type")

    # Numeric and range validation
    for field, (minimum, maximum) in VALID_RANGES.items():

        try:
            value = float(reading[field])

            if not math.isfinite(value):
                errors.append(f"Non-finite value: {field}")

            elif not minimum <= value <= maximum:
                errors.append(f"Out of range: {field}")

        except (ValueError, TypeError):
            errors.append(f"Invalid numeric value: {field}")

    return len(errors) == 0, errors


# Test cases
if __name__ == "__main__":

    valid_reading = {
        "Type": "L",
        "Air temperature [K]": 300.5,
        "Process temperature [K]": 310.2,
        "Rotational speed [rpm]": 1500,
        "Torque [Nm]": 40.5,
        "Tool wear [min]": 100
    }

    missing_reading = valid_reading.copy()
    missing_reading["Torque [Nm]"] = None

    invalid_reading = valid_reading.copy()
    invalid_reading["Rotational speed [rpm]"] = 500

    test_cases = {
        "VALID DATA": valid_reading,
        "MISSING DATA": missing_reading,
        "INVALID DATA": invalid_reading
    }

    print("DATA QUALITY TEST")
    print("-" * 40)

    for test_name, reading in test_cases.items():

        is_valid, errors = validate_sensor_data(reading)

        print(f"\n{test_name}:",
              "PASS" if is_valid else "REJECTED")

        for error in errors:
            print(" -", error)