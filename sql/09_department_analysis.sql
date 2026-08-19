-- ============================================================================
-- HR ANALYTICS DASHBOARD — SQL SCRIPT 09: DEPARTMENT ANALYSIS
-- ============================================================================
-- Department-level workforce metrics, comparisons, and benchmarking
-- to support department heads and HR business partners.
-- ============================================================================

-- ── 1. Department Overview Dashboard ────────────────────────────────────────
SELECT
    e.Department,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN e.Attrition = 'No' THEN 1 ELSE 0 END) AS Active,
    SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS Exited,
    ROUND(
        CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate,
    ROUND(AVG(e.Monthly_Salary), 0) AS Avg_Salary,
    ROUND(AVG(a.Attendance_Percentage), 1) AS Avg_Attendance,
    ROUND(AVG(p.Performance_Rating), 2) AS Avg_Performance,
    ROUND(AVG(s.Satisfaction_Index), 2) AS Avg_Satisfaction,
    ROUND(AVG(a.Overtime_Hours), 1) AS Avg_Overtime,
    ROUND(AVG(e.Years_at_Company), 1) AS Avg_Tenure
FROM Fact_Employee e
LEFT JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
LEFT JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
LEFT JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
GROUP BY e.Department
ORDER BY Total_Employees DESC;

-- ── 2. Department Benchmarking vs Company Average ───────────────────────────
WITH Company_Avg AS (
    SELECT
        ROUND(AVG(e.Monthly_Salary), 0) AS Co_Avg_Salary,
        ROUND(AVG(a.Attendance_Percentage), 1) AS Co_Avg_Attendance,
        ROUND(AVG(p.Performance_Rating), 2) AS Co_Avg_Performance,
        ROUND(AVG(s.Satisfaction_Index), 2) AS Co_Avg_Satisfaction,
        ROUND(
            CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
            COUNT(*) * 100, 1
        ) AS Co_Attrition_Rate
    FROM Fact_Employee e
    LEFT JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
    LEFT JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
    LEFT JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
)
SELECT
    e.Department,
    ROUND(AVG(e.Monthly_Salary), 0) AS Dept_Salary,
    ca.Co_Avg_Salary,
    ROUND(AVG(e.Monthly_Salary) - ca.Co_Avg_Salary, 0) AS Salary_vs_Avg,
    ROUND(AVG(a.Attendance_Percentage), 1) AS Dept_Attendance,
    ca.Co_Avg_Attendance,
    ROUND(AVG(p.Performance_Rating), 2) AS Dept_Performance,
    ca.Co_Avg_Performance,
    ROUND(
        CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Dept_Attrition,
    ca.Co_Attrition_Rate
FROM Fact_Employee e
LEFT JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
LEFT JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
LEFT JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
CROSS JOIN Company_Avg ca
GROUP BY e.Department, ca.Co_Avg_Salary, ca.Co_Avg_Attendance,
         ca.Co_Avg_Performance, ca.Co_Avg_Satisfaction, ca.Co_Attrition_Rate
ORDER BY e.Department;

-- ── 3. Department Gender Distribution ───────────────────────────────────────
SELECT
    Department,
    SUM(CASE WHEN Gender = 'Male' THEN 1 ELSE 0 END) AS Male_Count,
    SUM(CASE WHEN Gender = 'Female' THEN 1 ELSE 0 END) AS Female_Count,
    ROUND(
        CAST(SUM(CASE WHEN Gender = 'Female' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Female_Pct,
    COUNT(*) AS Total
FROM Fact_Employee
GROUP BY Department
ORDER BY Female_Pct DESC;

-- ── 4. Department Job Level Distribution ────────────────────────────────────
SELECT
    Department,
    SUM(CASE WHEN Job_Level = 1 THEN 1 ELSE 0 END) AS Level_1_Entry,
    SUM(CASE WHEN Job_Level = 2 THEN 1 ELSE 0 END) AS Level_2_Junior,
    SUM(CASE WHEN Job_Level = 3 THEN 1 ELSE 0 END) AS Level_3_Mid,
    SUM(CASE WHEN Job_Level = 4 THEN 1 ELSE 0 END) AS Level_4_Senior,
    SUM(CASE WHEN Job_Level = 5 THEN 1 ELSE 0 END) AS Level_5_Director,
    COUNT(*) AS Total
FROM Fact_Employee
GROUP BY Department
ORDER BY Department;

-- ── 5. Department Work Mode Distribution ────────────────────────────────────
SELECT
    Department,
    SUM(CASE WHEN Work_Mode = 'On-site' THEN 1 ELSE 0 END) AS On_Site,
    SUM(CASE WHEN Work_Mode = 'Remote' THEN 1 ELSE 0 END) AS Remote,
    SUM(CASE WHEN Work_Mode = 'Hybrid' THEN 1 ELSE 0 END) AS Hybrid,
    COUNT(*) AS Total
FROM Fact_Employee
GROUP BY Department
ORDER BY Department;

-- ── 6. Department Salary Spread ─────────────────────────────────────────────
SELECT
    Department,
    MIN(Monthly_Salary) AS Min_Salary,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary,
    MAX(Monthly_Salary) AS Max_Salary,
    MAX(Monthly_Salary) - MIN(Monthly_Salary) AS Salary_Spread,
    ROUND(
        CAST(MAX(Monthly_Salary) - MIN(Monthly_Salary) AS FLOAT) /
        AVG(Monthly_Salary) * 100, 1
    ) AS Spread_Pct
FROM Fact_Employee
GROUP BY Department
ORDER BY Salary_Spread DESC;

-- ── 7. Departments Requiring HR Intervention ────────────────────────────────
-- Flags departments with concerning metrics
WITH DeptMetrics AS (
    SELECT
        e.Department,
        COUNT(*) AS Employees,
        ROUND(
            CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
            COUNT(*) * 100, 1
        ) AS Attrition_Rate,
        ROUND(AVG(a.Attendance_Percentage), 1) AS Avg_Attendance,
        ROUND(AVG(s.Satisfaction_Index), 2) AS Avg_Satisfaction,
        ROUND(AVG(a.Overtime_Hours), 1) AS Avg_Overtime
    FROM Fact_Employee e
    LEFT JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
    LEFT JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
    GROUP BY e.Department
)
SELECT
    Department,
    Employees,
    Attrition_Rate,
    Avg_Attendance,
    Avg_Satisfaction,
    Avg_Overtime,
    CASE
        WHEN Attrition_Rate > 30 THEN '⚠ HIGH ATTRITION'
        ELSE 'OK'
    END AS Attrition_Flag,
    CASE
        WHEN Avg_Satisfaction < 2.5 THEN '⚠ LOW SATISFACTION'
        ELSE 'OK'
    END AS Satisfaction_Flag,
    CASE
        WHEN Avg_Overtime > 30 THEN '⚠ HIGH OVERTIME'
        ELSE 'OK'
    END AS Overtime_Flag
FROM DeptMetrics
ORDER BY Attrition_Rate DESC;

-- ── 8. Department Hiring Trends ─────────────────────────────────────────────
SELECT
    Department,
    Hire_Year,
    COUNT(*) AS Hires,
    SUM(COUNT(*)) OVER (PARTITION BY Department ORDER BY Hire_Year) AS Cumulative_Hires
FROM Fact_Employee
WHERE Hire_Year >= 2020
GROUP BY Department, Hire_Year
ORDER BY Department, Hire_Year;

-- ── 9. Top Departments with Employee Exits ──────────────────────────────────
SELECT
    Department,
    COUNT(*) AS Total_Exits,
    ROUND(
        CAST(COUNT(*) AS FLOAT) / SUM(COUNT(*)) OVER () * 100, 1
    ) AS Pct_of_All_Exits,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary_of_Exits,
    ROUND(AVG(Years_at_Company), 1) AS Avg_Tenure_of_Exits
FROM Fact_Employee
WHERE Attrition = 'Yes'
GROUP BY Department
ORDER BY Total_Exits DESC;

-- ── 10. Department Health Scorecard ─────────────────────────────────────────
WITH Scores AS (
    SELECT
        e.Department,
        -- Normalize scores to 0–100 scale
        ROUND(100 - (
            CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
            COUNT(*) * 100
        ), 1) AS Retention_Score,
        ROUND(AVG(a.Attendance_Percentage), 1) AS Attendance_Score,
        ROUND(AVG(p.Performance_Rating) / 5 * 100, 1) AS Performance_Score,
        ROUND(AVG(s.Satisfaction_Index) / 5 * 100, 1) AS Satisfaction_Score
    FROM Fact_Employee e
    LEFT JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
    LEFT JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
    LEFT JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
    GROUP BY e.Department
)
SELECT
    Department,
    Retention_Score,
    Attendance_Score,
    Performance_Score,
    Satisfaction_Score,
    ROUND((Retention_Score + Attendance_Score + Performance_Score + Satisfaction_Score) / 4, 1)
        AS Overall_Health_Score,
    RANK() OVER (
        ORDER BY (Retention_Score + Attendance_Score + Performance_Score + Satisfaction_Score) / 4 DESC
    ) AS Health_Rank
FROM Scores
ORDER BY Overall_Health_Score DESC;
