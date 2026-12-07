"""Emergency vehicle detection adapter placeholder."""


def detect_emergency_vehicle(frame):
    """Return no detections until a validated model and data pipeline are supplied."""
    if frame is None:
        raise ValueError("frame must not be None")
    return []
