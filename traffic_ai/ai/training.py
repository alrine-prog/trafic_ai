"""Run a baseline policy in the toy environment; no external signals are used."""

from traffic_ai.simulation.traffic_env import TrafficEnv
from traffic_ai.ai.dqn import DQNAgent


def run_episode(env=None, agent=None):
    env = env or TrafficEnv()
    agent = agent or DQNAgent()
    observation = env.reset()
    total_reward = 0.0
    done = False
    while not done:
        action = agent.act(observation)
        observation, reward, done, _ = env.step(action)
        total_reward += reward
    return total_reward


if __name__ == "__main__":
    print(f"Simulated episode reward: {run_episode():.1f}")
