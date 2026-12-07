"""Minimal SUMO-style intersection environment for safe, offline experiments."""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class Observation:
    queue_lengths: list[int]


class TrafficEnv:
    """Toy two-direction signal environment; it does not control real signals."""

    def __init__(self, max_queue: int = 20, horizon: int = 200):
        self.max_queue = max_queue
        self.horizon = horizon
        self.reset()

    def reset(self) -> Observation:
        self.queues = [0, 0]
        self.steps = 0
        return Observation(self.queues.copy())

    def step(self, action: int) -> tuple[Observation, float, bool, dict]:
        """Action 0/1 gives one simulated time step to that direction."""
        if action not in (0, 1):
            raise ValueError("action must be 0 or 1")
        self.steps += 1
        # Deterministic arrivals keep this example dependency-free and reproducible.
        arrivals = [1 if self.steps % 2 == 0 else 0, 1 if self.steps % 3 == 0 else 0]
        self.queues = [min(self.max_queue, q + a) for q, a in zip(self.queues, arrivals)]
        self.queues[action] = max(0, self.queues[action] - 2)
        reward = -float(sum(self.queues))
        done = self.steps >= self.horizon
        return Observation(self.queues.copy()), reward, done, {"queues": self.queues.copy()}
