# Infrastructure Monitoring and Alert System (IMAS)

A Python/Flask prototype for monitoring the host machine and checking authorized HTTP endpoints.

## Features
- CPU, memory, disk and network-counter collection using psutil
- HTTP endpoint availability and latency checks
- Configurable resource thresholds and alert records
- SQLite persistence and a browser dashboard
- JSON API and Dockerfile

## Run locally
Python 3.10+ recommended.

```bash
python -m venv .venv
# Windows PowerShell: .venv\\Scripts\\Activate.ps1
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000.

## Configure
Edit `config.json`. Only monitor systems you own or are authorized to check.

## Tests
```bash
pytest -q
```

## Docker
```bash
docker build -t imas .
docker run --rm -p 5000:5000 imas
```

## API
- `GET /health`
- `GET /api/metrics` (collects and stores a new sample)
- `GET /api/history` (returns recent samples and alerts)
- `GET /api/targets` (checks configured URLs)

## Architecture
Flask API -> metrics collector and HTTP checker -> SQLite -> dashboard.

## Limitations / next steps
This is a portfolio prototype, not production-hardened. Add authentication, role-based access, HTTPS, structured logs, background scheduling, alert delivery (email/webhook), database retention, robust integration tests and deployment secrets before production use. The current dashboard initiates collection when it polls the API. The disk root path may need adjustment on Windows.
