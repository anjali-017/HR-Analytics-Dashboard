-- ============================================================================
-- HR ANALYTICS DASHBOARD — SQL SCRIPT 02: INSERT / LOAD DATA
-- ============================================================================
-- Populates dimension tables and loads employee data into fact tables.
-- Assumes the processed CSV has been imported into Fact_Employee first.
-- ============================================================================

-- ── Populate Dim_Department ─────────────────────────────────────────────────
INSERT INTO Dim_Department (Department_ID, Department_Name) VALUES
    (1, 'Sales'),
    (2, 'Engineering'),
    (3, 'Human Resources'),
    (4, 'Marketing'),
    (5, 'Finance'),
    (6, 'Operations'),
    (7, 'Customer Support'),
    (8, 'Research'),
    (9, 'Legal');

-- ── Populate Dim_Education ──────────────────────────────────────────────────
INSERT INTO Dim_Education (Education_ID, Education_Level, Education_Rank) VALUES
    (1, 'High School', 1),
    (2, 'Associate Degree', 2),
    (3, 'Bachelor''s Degree', 3),
    (4, 'Master''s Degree', 4),
    (5, 'PhD', 5);

-- ── Populate Dim_Location ───────────────────────────────────────────────────
INSERT INTO Dim_Location (Location_ID, Location_Name) VALUES
    (1, 'New York'),
    (2, 'San Francisco'),
    (3, 'Chicago'),
    (4, 'Austin'),
    (5, 'Seattle'),
    (6, 'Boston'),
    (7, 'Denver'),
    (8, 'Remote');

-- ── Populate Dim_JobRole ────────────────────────────────────────────────────
INSERT INTO Dim_JobRole (JobRole_ID, Job_Role, Department_ID) VALUES
    -- Sales
    (1, 'Sales Executive', 1),
    (2, 'Sales Representative', 1),
    (3, 'Sales Manager', 1),
    (4, 'Account Manager', 1),
    -- Engineering
    (5, 'Software Engineer', 2),
    (6, 'Data Engineer', 2),
    (7, 'DevOps Engineer', 2),
    (8, 'QA Engineer', 2),
    (9, 'Engineering Manager', 2),
    -- Human Resources
    (10, 'HR Coordinator', 3),
    (11, 'HR Manager', 3),
    (12, 'Recruiter', 3),
    (13, 'HR Business Partner', 3),
    -- Marketing
    (14, 'Marketing Analyst', 4),
    (15, 'Content Strategist', 4),
    (16, 'Marketing Manager', 4),
    (17, 'Brand Manager', 4),
    -- Finance
    (18, 'Financial Analyst', 5),
    (19, 'Accountant', 5),
    (20, 'Finance Manager', 5),
    (21, 'Auditor', 5),
    -- Operations
    (22, 'Operations Analyst', 6),
    (23, 'Operations Manager', 6),
    (24, 'Supply Chain Analyst', 6),
    (25, 'Logistics Coordinator', 6),
    -- Customer Support
    (26, 'Support Specialist', 7),
    (27, 'Support Manager', 7),
    (28, 'Technical Support', 7),
    (29, 'Customer Success Manager', 7),
    -- Research
    (30, 'Research Scientist', 8),
    (31, 'Research Analyst', 8),
    (32, 'Lab Technician', 8),
    (33, 'Research Manager', 8),
    -- Legal
    (34, 'Legal Counsel', 9),
    (35, 'Compliance Officer', 9),
    (36, 'Paralegal', 9),
    (37, 'Legal Manager', 9);

-- ── Populate Dim_Date (2000–2026) ───────────────────────────────────────────
-- NOTE: In production, use a script to generate all dates.
-- Below is a representative sample for key years.
-- Full date dimension should be generated via Python or ETL tool.

-- ── Load Fact Tables from Processed CSV ─────────────────────────────────────
-- Method 1: SQLite .import command
--   .mode csv
--   .import data/processed/hr_analytics_clean.csv Fact_Employee_Staging
--   INSERT INTO Fact_Employee SELECT ... FROM Fact_Employee_Staging;

-- Method 2: PostgreSQL COPY
--   COPY Fact_Employee FROM 'data/processed/hr_analytics_clean.csv'
--   WITH (FORMAT csv, HEADER true);

-- Method 3: Python SQLAlchemy (recommended — see scripts/load_to_db.py)
--   df.to_sql('Fact_Employee', engine, if_exists='replace', index=False)

-- ── Populate Fact_Attendance from Fact_Employee ─────────────────────────────
INSERT INTO Fact_Attendance (
    Employee_ID, Working_Days, Days_Present, Days_Absent,
    Leave_Days, Late_Days, Attendance_Percentage,
    Overtime_Hours, Overtime_Category
)
SELECT
    Employee_ID, Working_Days, Days_Present, Days_Absent,
    Leave_Days, Late_Days, Attendance_Percentage,
    Overtime_Hours, Overtime_Category
FROM Fact_Employee;

-- ── Populate Fact_Performance from Fact_Employee ────────────────────────────
INSERT INTO Fact_Performance (
    Employee_ID, Performance_Rating, Previous_Performance_Rating,
    Performance_Change, Training_Hours, Training_Completed,
    Promotion_Last_5_Years
)
SELECT
    Employee_ID, Performance_Rating, Previous_Performance_Rating,
    Performance_Change, Training_Hours, Training_Completed,
    Promotion_Last_5_Years
FROM Fact_Employee;

-- ── Populate Fact_Satisfaction from Fact_Employee ────────────────────────────
INSERT INTO Fact_Satisfaction (
    Employee_ID, Job_Satisfaction, Work_Life_Balance,
    Environment_Satisfaction, Relationship_Satisfaction,
    Satisfaction_Index
)
SELECT
    Employee_ID, Job_Satisfaction, Work_Life_Balance,
    Environment_Satisfaction, Relationship_Satisfaction,
    Satisfaction_Index
FROM Fact_Employee;
