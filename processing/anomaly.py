import time

def check_sensor_integrity(signal_id, timestamp, vehicle_count):
    """
    Advanced integrity checks for sensors.
    Returns a severity-based status.
    """
    current_time = time.time()
    latency = current_time - timestamp
    
    if vehicle_count < 0:
        return "ERROR: Negative vehicle count (Sensor Malfunction)"
    
    if latency > 10:
        return "WARNING: High data latency (Possible Signal Delay)"
        
    return "HEALTHY"

def detect_anomaly(signal_id, timestamp):
    # This was the old simple version, keeping it for compatibility
    # but the dashboard will use the new logic
    return None
