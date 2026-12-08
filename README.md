
# DevOps Demo Application

Demo Python application for the project:

Development of Continuous Delivery System
in Kubernetes using Argo CD.

## Technologies

- Python 3.13
- FastAPI
- Uvicorn

## Endpoints

- GET / - application information
- GET /health - health check

## Current version

1.0.0

## Run locally

Install dependencies:

```bash
pip install -r requirements.txt
```

Start application:

```bash
uvicorn app.main:app --reload
```

Application URL:

http://127.0.0.1:8000