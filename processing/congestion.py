def detect_congestion(vehicle_count, avg_speed):
    if vehicle_count > 80 and avg_speed < 20:
        return "HIGH"
    elif vehicle_count > 50:
        return "MEDIUM"
    return "LOW"
