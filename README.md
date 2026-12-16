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
| GET | `/health/db` | Checks whether the application can connect to the database. Returns 503 if the database is down |
| GET | `/branches` | Lists all branch offices, ordered by id |
| GET | `/branches/{branch_id}` | Gets one branch office by its id. Returns 404 if it does not exist, 422 if the id is not a positive number |
| POST | `/branches` | Creates a new branch office. Returns 201 with the new branch, 409 if the branch code already exists, 422 if a field is missing or blank |

## Run Tests

```bash
python -m pytest -v
```