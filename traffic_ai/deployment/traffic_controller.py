"""Simulation-only controller; physical signal actuation is intentionally absent."""

VALID_PHASES = {0, 1}


def choose_phase(queue_lengths: list[int]) -> int:
    if len(queue_lengths) != 2 or any(q < 0 for q in queue_lengths):
        raise ValueError("queue_lengths must contain two non-negative values")
    return max(VALID_PHASES, key=lambda phase: queue_lengths[phase])


def apply_simulated_action(queue_lengths: list[int]) -> dict:
    return {"phase": choose_phase(queue_lengths), "simulation_only": True}
