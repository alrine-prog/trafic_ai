"""Small DQN interface for experiments; requires PyTorch for training."""

class DQNAgent:
    """Placeholder policy interface. Replace with a validated DQN implementation."""
    def __init__(self, action_count: int = 2):
        self.action_count = action_count

    def act(self, observation) -> int:
        # Safe baseline: choose the direction with the longest simulated queue.
        queues = observation.queue_lengths
        return max(range(self.action_count), key=lambda i: queues[i])

    def train(self, *args, **kwargs):
        raise NotImplementedError("Add replay-buffer/network training before use")
