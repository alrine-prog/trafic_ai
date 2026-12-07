"""Vehicle detection adapter placeholder for a future, validated CV model."""


def detect_vehicles(frame):
    """Return no detections until a model is configured; never infer control actions."""
    if frame is None:
        raise ValueError("frame must not be None")
    return []
