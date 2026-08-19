-- ============================================================================
-- HR ANALYTICS DASHBOARD — SQL SCRIPT 04: HR KPIs
-- ============================================================================
-- Core HR Key Performance Indicators — the analytical foundation for
-- executive dashboards and business reporting.
-- ============================================================================

-- ══════════════════════════════════════════════════════════════════════════════
-- WORKFORCE KPIs
-- ══════════════════════════════════════════════════════════════════════════════

-- ── 1. Total, Active, and Exited Employees ──────────────────────────────────
SELECT
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'No' THEN 1 ELSE 0 END) AS Active_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Exited,
    ROUND(AVG(Years_at_Company), 1) AS Avg_Tenure_Years,
    ROUND(AVG(Age), 1) AS Avg_Employee_Age
FROM Fact_Employee;

-- ── 2. New Hires by Year ────────────────────────────────────────────────────
SELECT
    Hire_Year,
    COUNT(*) AS New_Hires,
    SUM(COUNT(*)) OVER (ORDER BY Hire_Year) AS Cumulative_Hires
FROM Fact_Employee
GROUP BY Hire_Year
ORDER BY Hire_Year;

-- ══════════════════════════════════════════════════════════════════════════════
-- ATTRITION KPIs
-- ══════════════════════════════════════════════════════════════════════════════

-- ── 3. Overall Attrition Rate ───────────────────────────────────────────────
SELECT
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 2
    ) AS Attrition_Rate_Pct
FROM Fact_Employee;

-- ── 4. Attrition by Exit Year ───────────────────────────────────────────────
SELECT
    Exit_Year,
    COUNT(*) AS Exits,
    ROUND(
        CAST(COUNT(*) AS FLOAT) /
        (SELECT COUNT(*) FROM Fact_Employee) * 100, 2
    ) AS Exit_Rate_Pct
FROM Fact_Employee
WHERE Attrition = 'Yes' AND Exit_Year IS NOT NULL
GROUP BY Exit_Year
ORDER BY Exit_Year;

-- ── 5. Voluntary vs Involuntary Attrition ───────────────────────────────────
SELECT
    CASE
        WHEN Attrition_Reason IN ('Laid Off') THEN 'Involuntary'
        WHEN Attrition_Reason IN ('Retirement') THEN 'Retirement'
        ELSE 'Voluntary'
    END AS Attrition_Type,
    COUNT(*) AS Count,
    ROUND(
        CAST(COUNT(*) AS FLOAT) /
        SUM(COUNT(*)) OVER () * 100, 1
    ) AS Percentage
FROM Fact_Employee
WHERE Attrition = 'Yes'
GROUP BY
    CASE
        WHEN Attrition_Reason IN ('Laid Off') THEN 'Involuntary'
        WHEN Attrition_Reason IN ('Retirement') THEN 'Retirement'
        ELSE 'Voluntary'
    END
ORDER BY Count DESC;

-- ══════════════════════════════════════════════════════════════════════════════
-- ATTENDANCE KPIs
-- ══════════════════════════════════════════════════════════════════════════════

-- ── 6. Overall Attendance KPIs ──────────────────────────────────────────────
SELECT
    ROUND(AVG(a.Attendance_Percentage), 1) AS Avg_Attendance_Pct,
    ROUND(AVG(a.Days_Absent), 1) AS Avg_Absence_Days,
    ROUND(AVG(a.Leave_Days), 1) AS Avg_Leave_Days,
    ROUND(AVG(a.Late_Days), 1) AS Avg_Late_Days,
    ROUND(AVG(a.Overtime_Hours), 1) AS Avg_Overtime_Hours
FROM Fact_Attendance a;

-- ══════════════════════════════════════════════════════════════════════════════
-- SALARY KPIs
-- ══════════════════════════════════════════════════════════════════════════════

-- ── 7. Salary Summary KPIs ──────────────────────────────────────────────────
WITH SalaryStats AS (
    SELECT
        Monthly_Salary,
        PERCENT_RANK() OVER (ORDER BY Monthly_Salary) AS pct_rank
    FROM Fact_Employee
)
SELECT
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Monthly_Salary,
    MIN(Monthly_Salary) AS Min_Salary,
    MAX(Monthly_Salary) AS Max_Salary,
    MAX(Monthly_Salary) - MIN(Monthly_Salary) AS Salary_Range
FROM Fact_Employee;

-- ── 8. Average Salary Hike ──────────────────────────────────────────────────
SELECT
    ROUND(AVG(Salary_Hike_Percentage), 1) AS Avg_Salary_Hike_Pct,
    MIN(Salary_Hike_Percentage) AS Min_Hike,
    MAX(Salary_Hike_Percentage) AS Max_Hike
FROM Fact_Employee;

-- ══════════════════════════════════════════════════════════════════════════════
-- PERFORMANCE KPIs
-- ══════════════════════════════════════════════════════════════════════════════

-- ── 9. Performance Distribution ─────────────────────────────────────────────
SELECT
    ROUND(AVG(p.Performance_Rating), 2) AS Avg_Performance_Rating,
    ROUND(
        CAST(SUM(CASE WHEN p.Performance_Rating >= 4 THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS High_Performers_Pct,
    ROUND(
        CAST(SUM(CASE WHEN p.Performance_Rating <= 2 THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Low_Performers_Pct,
    ROUND(
        CAST(SUM(CASE WHEN p.Training_Completed = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Training_Completion_Rate_Pct
FROM Fact_Performance p;

-- ══════════════════════════════════════════════════════════════════════════════
-- SATISFACTION KPIs
-- ══════════════════════════════════════════════════════════════════════════════

-- ── 10. Satisfaction Summary ────────────────────────────────────────────────
SELECT
    ROUND(AVG(s.Job_Satisfaction), 2) AS Avg_Job_Satisfaction,
    ROUND(AVG(s.Work_Life_Balance), 2) AS Avg_Work_Life_Balance,
    ROUND(AVG(s.Environment_Satisfaction), 2) AS Avg_Environment_Satisfaction,
    ROUND(AVG(s.Relationship_Satisfaction), 2) AS Avg_Relationship_Satisfaction,
    ROUND(AVG(s.Satisfaction_Index), 2) AS Avg_Overall_Satisfaction
FROM Fact_Satisfaction s;

-- ══════════════════════════════════════════════════════════════════════════════
-- COMPREHENSIVE KPI DASHBOARD VIEW
-- ══════════════════════════════════════════════════════════════════════════════

-- ── 11. All KPIs in One View ────────────────────────────────────────────────
SELECT
    -- Workforce
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN e.Attrition = 'No' THEN 1 ELSE 0 END) AS Active_Employees,
    SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS Employees_Exited,

    -- Attrition
    ROUND(
        CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate,

    -- Salary
    ROUND(AVG(e.Monthly_Salary), 0) AS Avg_Monthly_Salary,
    ROUND(AVG(e.Annual_Salary), 0) AS Avg_Annual_Salary,

    -- Tenure
    ROUND(AVG(e.Years_at_Company), 1) AS Avg_Tenure,
    ROUND(AVG(e.Total_Working_Years), 1) AS Avg_Total_Experience,

    -- Attendance
    ROUND(AVG(a.Attendance_Percentage), 1) AS Avg_Attendance,
    ROUND(AVG(a.Overtime_Hours), 1) AS Avg_Overtime,

    -- Performance
    ROUND(AVG(p.Performance_Rating), 2) AS Avg_Performance,
    ROUND(AVG(p.Training_Hours), 0) AS Avg_Training_Hours,

    -- Satisfaction
    ROUND(AVG(s.Satisfaction_Index), 2) AS Avg_Satisfaction

FROM Fact_Employee e
LEFT JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
LEFT JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
LEFT JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID;
