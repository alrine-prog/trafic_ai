"""PPO policy interface reserved for offline simulation experiments."""

class PPOAgent:
    def __init__(self, action_count: int = 2):
        self.action_count = action_count

    def act(self, observation) -> int:
        queues = observation.queue_lengths
        return max(range(self.action_count), key=lambda i: queues[i])

    def train(self, *args, **kwargs):
        raise NotImplementedError("Add PPO rollout and optimization before use")
