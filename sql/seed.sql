TRUNCATE TABLE branch_offices, field_agents, staff, issues, users
RESTART IDENTITY;

INSERT INTO branch_offices (branch_code, branch_name)
VALUES 
    ('JPR', 'Jaipur'),
    ('DLH', 'Delhi'),
    ('IDR', 'Indore')
RETURNING *;


INSERT INTO field_agents(agent_id, full_name, mobile_number, branch_office_id)
VALUES 
    ('AG001', 'Ajay Shetty', '9484737342', 1),
    ('AG002', 'Akshay Saini', '9484734542', 1),
    ('AG003', 'Akshay Jat', '9482347342', 2),
    ('AG004', 'Arjun Sirohi', '9489765342', 2),
    ('AG005', 'Rohit Sen', '9484000342', 3),
    ('AG006', 'Varun Goyal', '9480003434', 3);
    

INSERT INTO staff(employee_id, full_name, role)
VALUES 
    ('EMP001', 'Karan Veer', 'EXECUTIVE'),
    ('EMP002', 'Som Sen', 'EXECUTIVE'),
    ('EMP003', 'Dhanush Kumar', 'EXECUTIVE'),
    ('EMP004', 'Jhanvi Chauhan', 'OFFICER'),
    ('EMP005', 'Rohan Khan', 'OFFICER');


--REGISTERED

INSERT INTO issues(field_agent_id, branch_office_id, category, description, registered_by, assigned_to)
VALUES 
(1, 1, 'MOBILE_DEVICE', 'Device is not charging', 1, 2),
(2, 1, 'MOBILE_DEVICE', 'Display broken', 1, NULL ),
(3, 2, 'BIOMETRIC_DEVICE', 'Device is not charging', 2, NULL );


--In progess--

INSERT INTO issues(field_agent_id, branch_office_id, category, description,registered_by,status, assigned_to)
VALUES 
(4,2, 'MICRO_ATM_APP','App is crashing',1, 'IN_PROGRESS',4 ),
(5,3, 'MOBILE_DEVICE', 'Display broken', 2, 'IN_PROGRESS', 4 ),
(6,3, 'BIOMETRIC_DEVICE', 'Cable broken', 2, 'IN_PROGRESS', 3 );

--Resolved--

INSERT INTO issues(field_agent_id, branch_office_id, category, description, registered_by, status, assigned_to, registered_at, resolution_notes, resolved_by, resolved_at)
VALUES
(4,2, 'MICRO_ATM_APP','App is crashing',1, 'RESOLVED',4 , now() - INTERVAL '3 days', 'App repushed', 4, now() - INTERVAL '2 days' ),
(5,3, 'MOBILE_DEVICE', 'Display broken', 2, 'RESOLVED', 4, now() - INTERVAL '4 days', 'Display replaced',4, now() - INTERVAL '2 days'  ),
(6,3, 'BIOMETRIC_DEVICE', 'Cable broken', 2, 'RESOLVED', 3 , now() - INTERVAL '2 days', 'Cable replaced',3, now() - INTERVAL '4 hours');



--Transfer

UPDATE field_agents
SET branch_office_id = 1
WHERE agent_id = 'AG006';



INSERT INTO issues(field_agent_id, branch_office_id, category, description, registered_by, assigned_to)
VALUES 
(6, (SELECT branch_office_id FROM field_agents WHERE id = 6), 'MOBILE_DEVICE', 'Device is not charging', 1, 2);





