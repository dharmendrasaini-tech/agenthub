# AgentHub

AgentHub is a backend application being developed to manage Field Agents, Branch Offices and technical issues reported by Field Agents.

The project aims to replace manual issue tracking with a centralized system.

## Project Status

V1 — Under development.

## Technology Stack

- Python 3.14
- FastAPI
- Uvicorn
- Pydantic
- Pydantic Settings
- Pytest

## Local Setup

Clone the repository:

```bash
git clone https://github.com/dharmendrasaini-tech/agenthub.git
cd agenthub
```

Create and activate a virtual environment:

```bash
python3.14 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Environment Configuration

Create a local configuration file:

```bash
cp .env.example .env
```

The application uses environment-based configuration for its name and execution environment.

## Run the Application

```bash
python -m uvicorn app.main:app --reload
```

API documentation: http://127.0.0.1:8000/docs

## Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks whether the application is running |

## Run Tests

```bash
python -m pytest -v
```