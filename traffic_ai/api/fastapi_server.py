"""Read-only demo API for simulated traffic observations."""

from fastapi import FastAPI
from pydantic import BaseModel, Field

app = FastAPI(title="Traffic AI Simulation API", version="0.1.0")

class TrafficState(BaseModel):
    queue_lengths: list[int] = Field(min_length=2, max_length=2)

@app.get("/health")
def health():
    return {"status": "ok", "mode": "simulation-only"}

@app.post("/recommend")
def recommend(state: TrafficState):
    """Suggest a simulated direction only; does not actuate traffic infrastructure."""
    direction = max(range(2), key=lambda i: state.queue_lengths[i])
    return {"simulated_direction": direction, "mode": "simulation-only"}
