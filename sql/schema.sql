CREATE TABLE branch_offices(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    branch_code TEXT UNIQUE NOT NULL,
    branch_name TEXT NOT NULL
);

CREATE TABLE field_agents(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    agent_id TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    mobile_number TEXT NOT NULL,
    branch_office_id INTEGER NOT NULL REFERENCES branch_offices(id)
);


CREATE TABLE staff(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    employee_id TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role in ('EXECUTIVE', 'OFFICER'))
);

CREATE TABLE issues(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    field_agent_id INTEGER NOT NULL REFERENCES field_agents(id),
    branch_office_id INTEGER NOT NULL REFERENCES branch_offices(id),
    category TEXT NOT NULL CHECK (category IN ('MICRO_ATM_APP', 'MOBILE_DEVICE', 'BIOMETRIC_DEVICE')),
    description TEXT NOT NULL,
    registered_by INTEGER NOT NULL REFERENCES staff(id),
    registered_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP,
    status TEXT NOT NULL DEFAULT 'REGISTERED' CHECK (status IN ('REGISTERED', 'IN_PROGRESS', 'RESOLVED')),
    assigned_to INTEGER REFERENCES staff(id),
    resolution_notes TEXT,
    resolved_by INTEGER REFERENCES staff(id),
    resolved_at TIMESTAMPTZ

    
);



