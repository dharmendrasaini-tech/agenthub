# AgentHub

AgentHub is a backend application to manage Field Agents, Branch Offices and technical issues reported by Field Agents.

The project aims to replace manual issue tracking with a centralized system.

## Project Status

V1 is deployed and running online.

## Live Demo

API documentation: https://agenthub-ihfk.onrender.com/docs

The app runs on a free server that sleeps when nobody uses it. The first request can take about a minute.

All business endpoints need a login. Without a token they return 401. The health endpoints are open.

## Technology Stack

- Python 3.14
- FastAPI
- PostgreSQL with psycopg
- Uvicorn
- Pydantic
- Pydantic Settings
- Pytest
- JWT for login tokens
- Argon2 for password hashing
- Docker
- Render (hosting) and Neon (PostgreSQL database)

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
| PATCH | `/branches/{branch_id}` | Updates the name of a branch office. The branch code cannot be changed. Returns 404 if the branch does not exist, 422 if the name is missing or blank |
| GET | `/branches/{branch_id}/agents` | Lists all agents of one branch office. Returns an empty list if the branch has no agents, 404 if the branch does not exist |
| GET | `/agents` | Lists all agents, ordered by id |
| GET | `/agents/{agent_id}` | Gets one agent by its agent id. Returns 404 if it does not exist |
| POST | `/agents` | Creates a new agent. Returns 201 with the new agent, 400 if the branch office does not exist, 409 if the agent id already exists, 422 if a field is missing or invalid |
| PATCH | `/agents/{agent_id}` | Updates the name, mobile number or branch office of an agent. Only the fields sent are changed. Returns 400 if no fields are sent or the branch office does not exist, 404 if the agent does not exist, 422 if a field is invalid |
| GET | `/staff` | Lists all staff members, ordered by id |
| GET | `/staff/{employee_id}` | Gets one staff member by employee id. Returns 404 if it does not exist |
| POST | `/staff` | Creates a new staff member. The role must be EXECUTIVE or OFFICER. Returns 201 with the new staff member, 409 if the employee id already exists, 422 if a field is missing or invalid |
| PATCH | `/staff/{employee_id}` | Updates the name or role of a staff member. Only the fields sent are changed. Returns 400 if no fields are sent, 404 if the staff member does not exist, 422 if a field is invalid |
| GET | `/issues` | Lists all issues, ordered by id. Can be filtered by `status` and `assigned_to`. Returns 422 if the status is unknown |
| GET | `/issues/{issue_id}` | Gets one issue by its id. Returns 404 if it does not exist, 422 if the id is not a positive number |
| POST | `/issues` | Registers a new issue. The branch office is taken from the agent. Returns 201 with the new issue, 400 if the agent or staff member does not exist, 422 if a field is missing or invalid |
| PATCH | `/issues/{issue_id}/assignment` | Assigns or reassigns an issue to a staff member. Returns 400 if the staff member does not exist, 404 if the issue does not exist, 409 if the issue is resolved or already assigned to this person, 422 if a field is invalid |
| PATCH | `/issues/{issue_id}/start` | Starts the work on an issue. Returns 404 if the issue does not exist, 409 if it is not registered or nobody is assigned |
| PATCH | `/issues/{issue_id}/resolve` | Resolves an issue with resolution notes. Returns 404 if the issue does not exist, 409 if it is not in progress, 422 if the notes are blank |

## Run Tests

```bash
python -m pytest -v
```