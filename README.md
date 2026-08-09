# AEGIS — Agentic AI Cybersecurity System

AEGIS is a student/hackathon prototype for real-time cybersecurity monitoring. It demonstrates a pipeline that observes network activity, detects anomalous behavior with machine learning, makes a response decision, records the action, and visualizes security events through a dashboard.

## Features
- Simulated traffic for safe demonstrations
- Optional real packet metadata capture with Scapy
- Isolation Forest anomaly detection
- Agent-style ALLOW / MONITOR / BLOCK decision layer
- Safe simulated IP blocking (no real firewall changes)
- FastAPI backend
- Streamlit dashboard
- Demo traffic generator
- Docker support for the API

> Safety: This repository is intended for defensive testing on systems/networks you own or are explicitly authorized to test. The default response layer only records a block decision; it does not modify the host firewall.

## Architecture

Traffic -> Monitoring -> Feature Extraction -> ML Detection -> Agent Decision -> Response -> Logs -> Dashboard

## Local Setup

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# Linux/macOS
source .venv/bin/activate

pip install -r requirements.txt
python models/train_model.py
uvicorn backend.app:app --reload
```

In another terminal:
```bash
streamlit run frontend/dashboard.py
```

API docs: http://127.0.0.1:8000/docs
Dashboard: http://localhost:8501

## Safe Hackathon Demo

```bash
python traffic_generator.py
```

Choose normal traffic or a high-frequency test against your local AEGIS API.

## Important ML Note

The included Isolation Forest model is a demonstration model trained on synthetic request-frequency data. It is not a production IDS. A production system should use representative datasets, multiple network features, validation metrics, and false-positive controls.

## Docker

```bash
docker build -t aegis-api .
docker run --rm -p 8000:8000 aegis-api
```

## Agentic Loop

1. Observe network activity.
2. Detect abnormal behavior.
3. Evaluate threat severity.
4. Choose ALLOW, MONITOR, or BLOCK.
5. Execute a safe response action.
6. Record the result for monitoring and future improvement.
