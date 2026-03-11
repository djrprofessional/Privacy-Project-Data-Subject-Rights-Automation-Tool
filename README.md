# DSAR Automation Engine

A FastAPI service that models a simple Data Subject Access Request workflow from intake through response packaging.

## Features
- Create DSAR cases via API
- Verify requestor identity with a mock rule
- Search sample data sources for matching records
- Generate a redacted response package in JSON
- Track request state for workflow demos

## Stack
- Python 3.11
- FastAPI
- Pydantic

## Run
```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

## Endpoints
- `POST /requests`
- `POST /requests/{request_id}/verify`
- `POST /requests/{request_id}/collect`
- `GET /requests/{request_id}`

## Why it matters
This project shows how privacy requirements can be turned into workflow orchestration rather than handled through email and spreadsheets.
