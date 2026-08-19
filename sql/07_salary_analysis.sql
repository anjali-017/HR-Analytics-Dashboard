-- ============================================================================
-- HR ANALYTICS DASHBOARD — SQL SCRIPT 07: SALARY ANALYSIS
-- ============================================================================
-- Comprehensive salary and compensation analysis across dimensions.
-- ============================================================================

-- ── 1. Overall Salary Summary ───────────────────────────────────────────────
SELECT
    COUNT(*) AS Total_Employees,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Monthly_Salary,
    MIN(Monthly_Salary) AS Min_Salary,
    MAX(Monthly_Salary) AS Max_Salary,
    MAX(Monthly_Salary) - MIN(Monthly_Salary) AS Salary_Range,
    ROUND(AVG(Annual_Salary), 0) AS Avg_Annual_Salary,
    ROUND(AVG(Bonus), 0) AS Avg_Bonus,
    ROUND(AVG(Salary_Hike_Percentage), 1) AS Avg_Hike_Pct
FROM Fact_Employee;

-- ── 2. Salary by Department ─────────────────────────────────────────────────
SELECT
    Department,
    COUNT(*) AS Employees,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary,
    MIN(Monthly_Salary) AS Min_Salary,
    MAX(Monthly_Salary) AS Max_Salary,
    ROUND(AVG(Salary_Hike_Percentage), 1) AS Avg_Hike,
    ROUND(AVG(Bonus), 0) AS Avg_Bonus,
    RANK() OVER (ORDER BY AVG(Monthly_Salary) DESC) AS Salary_Rank
FROM Fact_Employee
GROUP BY Department
ORDER BY Avg_Salary DESC;

-- ── 3. Salary by Job Role ───────────────────────────────────────────────────
SELECT
    Job_Role,
    Department,
    COUNT(*) AS Employees,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary,
    MIN(Monthly_Salary) AS Min_Salary,
    MAX(Monthly_Salary) AS Max_Salary,
    ROUND(AVG(Annual_Salary), 0) AS Avg_Annual
FROM Fact_Employee
GROUP BY Job_Role, Department
ORDER BY Avg_Salary DESC;

-- ── 4. Salary by Job Level ──────────────────────────────────────────────────
SELECT
    Job_Level,
    Job_Level_Label,
    COUNT(*) AS Employees,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary,
    MIN(Monthly_Salary) AS Min_Salary,
    MAX(Monthly_Salary) AS Max_Salary,
    ROUND(AVG(Years_at_Company), 1) AS Avg_Tenure,
    ROUND(AVG(Total_Working_Years), 1) AS Avg_Experience
FROM Fact_Employee
GROUP BY Job_Level, Job_Level_Label
ORDER BY Job_Level;

-- ── 5. Salary by Experience Level ───────────────────────────────────────────
SELECT
    Experience_Level,
    COUNT(*) AS Employees,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary,
    ROUND(AVG(Annual_Salary), 0) AS Avg_Annual,
    ROUND(AVG(Salary_Hike_Percentage), 1) AS Avg_Hike
FROM Fact_Employee
GROUP BY Experience_Level
ORDER BY
    CASE Experience_Level
        WHEN 'Entry' THEN 1
        WHEN 'Junior' THEN 2
        WHEN 'Mid' THEN 3
        WHEN 'Senior' THEN 4
        WHEN 'Expert' THEN 5
    END;

-- ── 6. Salary Band Distribution ────────────────────────────────────────────
SELECT
    Salary_Band,
    COUNT(*) AS Employees,
    ROUND(
        CAST(COUNT(*) AS FLOAT) / SUM(COUNT(*)) OVER () * 100, 1
    ) AS Percentage,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary,
    MIN(Monthly_Salary) AS Band_Min,
    MAX(Monthly_Salary) AS Band_Max
FROM Fact_Employee
GROUP BY Salary_Band
ORDER BY
    CASE Salary_Band
        WHEN 'Low' THEN 1
        WHEN 'Lower-Mid' THEN 2
        WHEN 'Mid' THEN 3
        WHEN 'Upper-Mid' THEN 4
        WHEN 'High' THEN 5
    END;

-- ── 7. Salary vs Attrition ─────────────────────────────────────────────────
SELECT
    Attrition,
    COUNT(*) AS Employees,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary,
    ROUND(AVG(Salary_Hike_Percentage), 1) AS Avg_Hike,
    ROUND(AVG(Bonus), 0) AS Avg_Bonus
FROM Fact_Employee
GROUP BY Attrition;

-- ── 8. Salary Hike Distribution ────────────────────────────────────────────
SELECT
    CASE
        WHEN Salary_Hike_Percentage < 5 THEN '0-5%'
        WHEN Salary_Hike_Percentage < 10 THEN '5-10%'
        WHEN Salary_Hike_Percentage < 15 THEN '10-15%'
        WHEN Salary_Hike_Percentage < 20 THEN '15-20%'
        ELSE '20%+'
    END AS Hike_Range,
    COUNT(*) AS Employees,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM Fact_Employee
GROUP BY
    CASE
        WHEN Salary_Hike_Percentage < 5 THEN '0-5%'
        WHEN Salary_Hike_Percentage < 10 THEN '5-10%'
        WHEN Salary_Hike_Percentage < 15 THEN '10-15%'
        WHEN Salary_Hike_Percentage < 20 THEN '15-20%'
        ELSE '20%+'
    END
ORDER BY Hike_Range;

-- ── 9. Average Salary Hike by Department ────────────────────────────────────
SELECT
    Department,
    ROUND(AVG(Salary_Hike_Percentage), 1) AS Avg_Hike,
    MIN(Salary_Hike_Percentage) AS Min_Hike,
    MAX(Salary_Hike_Percentage) AS Max_Hike,
    ROUND(AVG(CASE WHEN Attrition = 'Yes' THEN Salary_Hike_Percentage END), 1) AS Avg_Hike_Left,
    ROUND(AVG(CASE WHEN Attrition = 'No' THEN Salary_Hike_Percentage END), 1) AS Avg_Hike_Active
FROM Fact_Employee
GROUP BY Department
ORDER BY Avg_Hike DESC;

-- ── 10. Gender Pay Analysis ─────────────────────────────────────────────────
SELECT
    Gender,
    Department,
    COUNT(*) AS Employees,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary,
    ROUND(AVG(Annual_Salary), 0) AS Avg_Annual
FROM Fact_Employee
GROUP BY Gender, Department
ORDER BY Department, Gender;

-- ── 11. Salary Percentile Analysis (Window Function) ────────────────────────
WITH SalaryPercentiles AS (
    SELECT
        Department,
        Monthly_Salary,
        PERCENT_RANK() OVER (PARTITION BY Department ORDER BY Monthly_Salary) AS Pct_Rank
    FROM Fact_Employee
)
SELECT
    Department,
    ROUND(MAX(CASE WHEN Pct_Rank <= 0.25 THEN Monthly_Salary END), 0) AS P25,
    ROUND(MAX(CASE WHEN Pct_Rank <= 0.50 THEN Monthly_Salary END), 0) AS P50_Median,
    ROUND(MAX(CASE WHEN Pct_Rank <= 0.75 THEN Monthly_Salary END), 0) AS P75,
    ROUND(MAX(CASE WHEN Pct_Rank <= 0.90 THEN Monthly_Salary END), 0) AS P90
FROM SalaryPercentiles
GROUP BY Department
ORDER BY P50_Median DESC;
