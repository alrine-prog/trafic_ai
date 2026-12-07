from traffic_ai.simulation.traffic_env import TrafficEnv


def test_environment_reset_and_step():
    env = TrafficEnv(horizon=1)
    initial = env.reset()
    assert initial.queue_lengths == [0, 0]

    observation, reward, done, info = env.step(0)
    assert len(observation.queue_lengths) == 2
    assert isinstance(reward, float)
    assert done is True
    assert "queues" in info
