# AgentHub

AgentHub is a backend application for managing Field Agents, Branch Offices, staff members, and technical issues reported by Field Agents.

It provides a centralized way to register issues, assign responsibility, track progress, and record resolution details.

## Why This Project

I previously worked in a payments bank and saw how technical problems reported by field agents were handled.

It was not always easy to identify who was responsible for an issue or which problems were still pending. I built AgentHub to bring this workflow into one place, with clear issue ownership and status tracking.

## Key Features

- Manage Branch Offices and Field Agents.
- Manage staff members with OFFICER and EXECUTIVE roles.
- Register technical issues against Field Agents.
- Assign and reassign issues to staff members.
- Track issue status through REGISTERED, IN_PROGRESS, and RESOLVED.
- Record resolution notes and resolution details.
- Filter issues by status and assigned staff member.
- Protect business endpoints with JWT-based authentication.
- Allow only ADMIN users to create or update staff. Other users get 403 Forbidden.
- Hash passwords using Argon2.

## Project Status

**V1 is deployed and available online.**

## Live Demo

- **Interactive API documentation:** https://agenthub-ihfk.onrender.com/docs

The application is hosted on Render's free tier and uses Neon for PostgreSQL. The server may spin down after inactivity, so the first request can take approximately a minute to respond.

The health-check endpoints are public. The business endpoints require a valid access token; unauthenticated requests return **401 Unauthorized**.

## Technology Stack

| Area | Technology |
|---|---|
| Language | Python 3.14 |
| API framework | FastAPI |
| Database | PostgreSQL |
| Database driver | psycopg 3 |
| Validation | Pydantic |
| Configuration | Pydantic Settings |
| Authentication | JWT (PyJWT) |
| Password hashing | Argon2 |
| ASGI server | Uvicorn |
| Testing | Pytest |
| Containerization | Docker |
| Hosting | Render |
| Managed database | Neon |

## Application Architecture

The application separates HTTP routing, business operations, data access, and database connectivity.

~~~mermaid
flowchart TD
    Client[API Client / Swagger UI] --> API[FastAPI Application]
    API --> Routers[API Routers]
    Routers --> Services[Service Layer]
    Routers --> Repositories[Repository Layer]
    Services --> Repositories
    Repositories --> DBModule[Database Connection - psycopg]
    DBModule --> DB[(PostgreSQL)]
~~~

## Issue Lifecycle

An issue moves through the following statuses:

~~~mermaid
stateDiagram-v2
    [*] --> REGISTERED
    REGISTERED --> IN_PROGRESS: Assigned and work started
    IN_PROGRESS --> RESOLVED: Resolution recorded
    RESOLVED --> [*]
~~~

## API Endpoints

All endpoints below are relative to the application base URL. Only the health endpoints and POST /auth/login are open. All other endpoints need a bearer access token.

### Health

| Method | Endpoint | Description |
|---|---|---|
| GET | /health | Checks whether the application is running. |
| GET | /health/db | Checks database connectivity; returns 503 if the database is unavailable. |

### Authentication

| Method | Endpoint | Description |
|---|---|---|
| POST | /auth/login | Authenticates a staff user and returns a JWT access token. |
| GET | /auth/me | Returns the currently authenticated user. |

### Branch Offices

| Method | Endpoint | Description |
|---|---|---|
| GET | /branches | Lists branch offices, ordered by ID. |
| GET | /branches/{branch_id} | Retrieves a branch office by ID. |
| POST | /branches | Creates a branch office. |
| PATCH | /branches/{branch_id} | Updates a branch office name. The branch code cannot be changed. |
| GET | /branches/{branch_id}/agents | Lists the agents assigned to a branch office. |

### Field Agents

| Method | Endpoint | Description |
|---|---|---|
| GET | /agents | Lists Field Agents, ordered by ID. |
| GET | /agents/{agent_id} | Retrieves a Field Agent by agent ID. |
| POST | /agents | Creates a Field Agent. |
| PATCH | /agents/{agent_id} | Updates an agent's name, mobile number, or branch office. |

### Staff

| Method | Endpoint | Description |
|---|---|---|
| GET | /staff | Lists staff members, ordered by ID. |
| GET | /staff/{employee_id} | Retrieves a staff member by employee ID. |
| POST | /staff | Creates a staff member (ADMIN only). Supported roles are OFFICER and EXECUTIVE. |
| PATCH | /staff/{employee_id} | Updates a staff member's name or role (ADMIN only). |

### Issues

| Method | Endpoint | Description |
|---|---|---|
| GET | /issues | Lists issues. Supports optional status and assigned_to filters. |
| GET | /issues/{issue_id} | Retrieves an issue by ID. |
| POST | /issues | Registers an issue against a Field Agent. The branch office is derived from the agent. |
| PATCH | /issues/{issue_id}/assignment | Assigns or reassigns an issue to a staff member. |
| PATCH | /issues/{issue_id}/start | Moves an assigned issue into the in-progress state. |
| PATCH | /issues/{issue_id}/resolve | Resolves an in-progress issue and records resolution notes. |

## Database Schema

The database schema is defined in [sql/schema.sql](sql/schema.sql). It creates the following core tables:

- **branch_offices:** branch office records.
- **field_agents:** Field Agents and their branch-office relationship.
- **staff:** staff members and their application roles.
- **issues:** issue details, assignment, status, and resolution information.
- **users:** login credentials and account status linked to staff members.

The main relationships are:

~~~mermaid
erDiagram
    BRANCH_OFFICES ||--o{ FIELD_AGENTS : has
    BRANCH_OFFICES ||--o{ ISSUES : has
    FIELD_AGENTS ||--o{ ISSUES : reports
    STAFF ||--o{ ISSUES : registers
    STAFF o|--o{ ISSUES : assigned_to
    STAFF o|--o{ ISSUES : resolves
    STAFF ||--o| USERS : has_login

    BRANCH_OFFICES {
        int id PK
        string branch_code UK
        string branch_name
    }
    FIELD_AGENTS {
        int id PK
        string agent_id UK
        string full_name
        string mobile_number
        int branch_office_id FK
    }
    STAFF {
        int id PK
        string employee_id UK
        string full_name
        string role
    }
    ISSUES {
        int id PK
        int field_agent_id FK
        int branch_office_id FK
        int registered_by FK
        int assigned_to FK
        int resolved_by FK
        string status
        string resolution_notes
    }
    USERS {
        int id PK
        int staff_id FK
        string password_hash
        string role
        boolean is_active
    }
~~~

## Local Setup

### Prerequisites

- Python 3.14
- PostgreSQL
- Git

### 1. Clone the repository

~~~bash
git clone https://github.com/dharmendrasaini-tech/agenthub.git
cd agenthub
~~~

### 2. Create and activate a virtual environment

~~~bash
python3.14 -m venv .venv
source .venv/bin/activate
~~~

### 3. Install dependencies

~~~bash
python -m pip install -r requirements.txt
~~~

### 4. Create the database

Create a PostgreSQL database for the application, for example:

~~~sql
CREATE DATABASE agenthub;
~~~

### 5. Configure environment variables

Create your local environment file:

~~~bash
cp .env.example .env
~~~

Update the values in .env for your local environment:

~~~env
APP_NAME=AgentHub
APP_ENV=development
DATABASE_URL=postgresql://agenthub_user:your_password@localhost:5432/agenthub
JWT_SECRET_KEY=replace_with_a_long_random_secret
~~~

Use your own PostgreSQL username, password, and database name. Keep .env private and never commit real credentials or secret keys.

### 6. Create the database tables

The application does not create the tables automatically. Apply the SQL schema from the repository:

~~~bash
psql "postgresql://agenthub_user:your_password@localhost:5432/agenthub" -f sql/schema.sql
~~~

Replace the connection details with the same values used in your .env file.

### 7. Load the demo data and create a login account

Load the demo data. Use this only on an empty database, because it deletes existing rows:

~~~bash
psql "postgresql://agenthub_user:your_password@localhost:5432/agenthub" -f sql/seed.sql
~~~

Create the first login account, for example for employee ID EMP001 with the role ADMIN:

~~~bash
python -m scripts.create_user
~~~

The script asks for the employee ID, the role and a password with at least 8 characters.

### 8. Run the application

~~~bash
python -m uvicorn app.main:app --reload
~~~

The API will be available at:

- **API:** http://127.0.0.1:8000
- **Interactive documentation:** http://127.0.0.1:8000/docs

## Authentication

The login endpoint uses OAuth2 password form fields:

- **username:** staff employee ID
- **password:** the user's password

Send a POST request to /auth/login. The response contains an access token and its token type.

In Swagger UI:

1. Open /docs and click **Authorize**.
2. Enter the employee ID as username, and the password. Leave the other fields empty.
3. Swagger gets the token and sends it with each request.

A token is valid for 60 minutes. Accounts are created with the script from step 7 of the local setup.

## Running Tests

Run the test suite from the project root:

~~~bash
python -m pytest -v
~~~
