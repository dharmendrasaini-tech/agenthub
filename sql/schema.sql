CREATE TABLE branch_offices(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    branch_code TEXT UNIQUE NOT NULL,
    branch_name TEXT NOT NULL,
    CONSTRAINT branch_name_not_blank
    CHECK (btrim(branch_name) <> ''),

    CONSTRAINT branch_code_not_blank
    CHECK (btrim(branch_code) <> '')
);

CREATE TABLE field_agents(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    agent_id TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    mobile_number TEXT NOT NULL,
    branch_office_id INTEGER NOT NULL REFERENCES branch_offices(id),

    CONSTRAINT agent_id_not_blank CHECK (btrim(agent_id) <> ''),
    CONSTRAINT field_agent_name_not_blank CHECK (btrim(full_name) <> ''),
    CONSTRAINT agent_mobile_format CHECK (mobile_number ~ '^[6-9][0-9]{9}$')
);


CREATE TABLE staff(
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    employee_id TEXT UNIQUE NOT NULL,
    full_name TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role in ('EXECUTIVE', 'OFFICER')),
    CONSTRAINT employee_id_not_blank CHECK (btrim(employee_id) <> ''),
    CONSTRAINT staff_name_not_blank CHECK (btrim(full_name) <> '')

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
    resolved_at TIMESTAMPTZ,

    CONSTRAINT issues_description_not_blank
    CHECK (btrim(description) <> ''),

    CONSTRAINT issues_assignment_check
    CHECK (status = 'REGISTERED' OR assigned_to IS NOT NULL),

    CONSTRAINT issues_resolution_check
    CHECK ( (status = 'RESOLVED' AND resolution_notes IS NOT NULL
    AND btrim(resolution_notes) <> '' AND resolved_by IS NOT NULL AND resolved_at IS NOT NULL)
    OR (status <> 'RESOLVED' AND resolution_notes IS NULL AND resolved_by IS NULL and resolved_at IS NULL)),

    CONSTRAINT issues_resolver_is_assignee
    CHECK (resolved_by IS NULL OR resolved_by = assigned_to),

    CONSTRAINT issues_resolved_after_registered
    CHECK (resolved_at IS NULL OR resolved_at >= registered_at)

);

CREATE TABLE users (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    staff_id INTEGER UNIQUE NOT NULL REFERENCES staff(id),
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL CHECK (role IN ('ADMIN', 'OFFICER', 'EXECUTIVE')),
    is_active BOOLEAN NOT NULL DEFAULT TRUE ,
    created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP

);




