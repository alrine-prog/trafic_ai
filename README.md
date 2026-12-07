# Traffic AI

A simulation-only starter for an AI-assisted traffic management system.

> This repository does not control real vehicles or traffic infrastructure. Vehicle detection, emergency detection, DQN, PPO, and physical actuation require further implementation, validation, and safety review.

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e ".[dev]"
```

## Run tests

```bash
pytest
```

## Run a simulated episode

```bash
python -m traffic_ai.ai.training
```

## Run the demo API

```bash
uvicorn traffic_ai.api.fastapi_server:app --reload
```

Open `http://127.0.0.1:8000/docs` for the interactive API documentation.

## Safety scope

The current API only recommends simulated phases. It has no camera, SUMO TrACI connection, signal cabinet interface, emergency override, or physical actuator.
