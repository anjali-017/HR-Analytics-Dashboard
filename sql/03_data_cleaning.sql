-- ============================================================================
-- HR ANALYTICS DASHBOARD — SQL SCRIPT 03: DATA CLEANING
-- ============================================================================
-- Demonstrates SQL-based data quality checks and cleaning operations.
-- These queries validate the data and identify issues.
-- ============================================================================

-- ── 1. Check for Duplicate Employee IDs ─────────────────────────────────────
SELECT
    Employee_ID,
    COUNT(*) AS Occurrences
FROM Fact_Employee
GROUP BY Employee_ID
HAVING COUNT(*) > 1
ORDER BY Occurrences DESC;

-- ── 2. Identify Null Values in Critical Columns ────────────────────────────
SELECT
    'Employee_ID'       AS Column_Name, COUNT(*) - COUNT(Employee_ID)       AS Null_Count FROM Fact_Employee
UNION ALL SELECT
    'Employee_Name',                    COUNT(*) - COUNT(Employee_Name)                  FROM Fact_Employee
UNION ALL SELECT
    'Department',                       COUNT(*) - COUNT(Department)                     FROM Fact_Employee
UNION ALL SELECT
    'Monthly_Salary',                   COUNT(*) - COUNT(Monthly_Salary)                 FROM Fact_Employee
UNION ALL SELECT
    'Performance_Rating',               COUNT(*) - COUNT(Performance_Rating)             FROM Fact_Employee
UNION ALL SELECT
    'Attrition',                        COUNT(*) - COUNT(Attrition)                      FROM Fact_Employee;

-- ── 3. Validate Salary Consistency (Annual = Monthly × 12) ──────────────────
SELECT
    Employee_ID,
    Employee_Name,
    Monthly_Salary,
    Annual_Salary,
    Monthly_Salary * 12 AS Expected_Annual,
    Annual_Salary - (Monthly_Salary * 12) AS Discrepancy
FROM Fact_Employee
WHERE Annual_Salary != Monthly_Salary * 12;

-- ── 4. Validate Attendance Consistency ──────────────────────────────────────
-- Days_Present + Days_Absent + Leave_Days should equal Working_Days
SELECT
    e.Employee_ID,
    e.Employee_Name,
    a.Working_Days,
    a.Days_Present,
    a.Days_Absent,
    a.Leave_Days,
    (a.Days_Present + a.Days_Absent + a.Leave_Days) AS Calculated_Total,
    a.Working_Days - (a.Days_Present + a.Days_Absent + a.Leave_Days) AS Discrepancy
FROM Fact_Employee e
JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
WHERE (a.Days_Present + a.Days_Absent + a.Leave_Days) != a.Working_Days;

-- ── 5. Validate Attendance Percentage ───────────────────────────────────────
SELECT
    e.Employee_ID,
    e.Employee_Name,
    a.Days_Present,
    a.Working_Days,
    a.Attendance_Percentage,
    ROUND(CAST(a.Days_Present AS FLOAT) / a.Working_Days * 100, 1) AS Calculated_Pct,
    a.Attendance_Percentage - ROUND(CAST(a.Days_Present AS FLOAT) / a.Working_Days * 100, 1) AS Discrepancy
FROM Fact_Employee e
JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
WHERE ABS(a.Attendance_Percentage - ROUND(CAST(a.Days_Present AS FLOAT) / a.Working_Days * 100, 1)) > 0.5;

-- ── 6. Validate Attrition / Exit Date Consistency ───────────────────────────
-- Employees who left must have an Exit_Date
SELECT
    Employee_ID,
    Employee_Name,
    Attrition,
    Employment_Status,
    Exit_Date,
    CASE
        WHEN Attrition = 'Yes' AND Exit_Date IS NULL THEN 'MISSING EXIT DATE'
        WHEN Attrition = 'No' AND Exit_Date IS NOT NULL THEN 'UNEXPECTED EXIT DATE'
        ELSE 'OK'
    END AS Validation_Status
FROM Fact_Employee
WHERE (Attrition = 'Yes' AND Exit_Date IS NULL)
   OR (Attrition = 'No' AND Exit_Date IS NOT NULL);

-- ── 7. Check for Invalid Ratings (must be 1–5) ─────────────────────────────
SELECT
    e.Employee_ID,
    e.Employee_Name,
    p.Performance_Rating,
    p.Previous_Performance_Rating,
    s.Job_Satisfaction,
    s.Work_Life_Balance,
    s.Environment_Satisfaction,
    s.Relationship_Satisfaction
FROM Fact_Employee e
JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
WHERE p.Performance_Rating NOT BETWEEN 1 AND 5
   OR p.Previous_Performance_Rating NOT BETWEEN 1 AND 5
   OR s.Job_Satisfaction NOT BETWEEN 1 AND 5
   OR s.Work_Life_Balance NOT BETWEEN 1 AND 5
   OR s.Environment_Satisfaction NOT BETWEEN 1 AND 5
   OR s.Relationship_Satisfaction NOT BETWEEN 1 AND 5;

-- ── 8. Check for Impossible Age / Experience Combinations ───────────────────
SELECT
    Employee_ID,
    Employee_Name,
    Age,
    Total_Working_Years,
    Years_at_Company,
    CASE
        WHEN Total_Working_Years > Age - 16 THEN 'WORKING YEARS EXCEED POSSIBLE RANGE'
        WHEN Years_at_Company > Total_Working_Years THEN 'TENURE EXCEEDS TOTAL EXPERIENCE'
        ELSE 'OK'
    END AS Validation_Issue
FROM Fact_Employee
WHERE Total_Working_Years > Age - 16
   OR Years_at_Company > Total_Working_Years;

-- ── 9. Check for Negative or Zero Salaries ──────────────────────────────────
SELECT
    Employee_ID,
    Employee_Name,
    Monthly_Salary,
    Annual_Salary,
    Department,
    Job_Role
FROM Fact_Employee
WHERE Monthly_Salary <= 0
   OR Annual_Salary <= 0;

-- ── 10. Summary of Data Quality ─────────────────────────────────────────────
SELECT
    COUNT(*) AS Total_Records,
    COUNT(DISTINCT Employee_ID) AS Unique_Employees,
    COUNT(*) - COUNT(DISTINCT Employee_ID) AS Duplicate_IDs,
    SUM(CASE WHEN Monthly_Salary <= 0 THEN 1 ELSE 0 END) AS Invalid_Salaries,
    SUM(CASE WHEN Attrition = 'Yes' AND Exit_Date IS NULL THEN 1 ELSE 0 END) AS Missing_Exit_Dates,
    SUM(CASE WHEN Age < 18 OR Age > 70 THEN 1 ELSE 0 END) AS Invalid_Ages,
    SUM(CASE WHEN Total_Working_Years > Age - 16 THEN 1 ELSE 0 END) AS Invalid_Experience
FROM Fact_Employee;
