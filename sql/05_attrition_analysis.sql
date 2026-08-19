-- ============================================================================
-- HR ANALYTICS DASHBOARD — SQL SCRIPT 05: ATTRITION ANALYSIS
-- ============================================================================
-- Deep-dive analysis of employee attrition patterns to identify risk factors
-- and inform retention strategies.
-- ============================================================================

-- ── 1. Overall Attrition Rate ───────────────────────────────────────────────
SELECT
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 2
    ) AS Attrition_Rate
FROM Fact_Employee;

-- ── 2. Attrition by Department ──────────────────────────────────────────────
SELECT
    Department,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate,
    RANK() OVER (
        ORDER BY CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) / COUNT(*) DESC
    ) AS Risk_Rank
FROM Fact_Employee
GROUP BY Department
ORDER BY Attrition_Rate DESC;

-- ── 3. Attrition by Job Role ────────────────────────────────────────────────
SELECT
    Job_Role,
    Department,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM Fact_Employee
GROUP BY Job_Role, Department
HAVING COUNT(*) >= 10
ORDER BY Attrition_Rate DESC;

-- ── 4. Attrition by Age Group ───────────────────────────────────────────────
SELECT
    Age_Group,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary
FROM Fact_Employee
GROUP BY Age_Group
ORDER BY Age_Group;

-- ── 5. Attrition by Gender ─────────────────────────────────────────────────
SELECT
    Gender,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM Fact_Employee
GROUP BY Gender;

-- ── 6. Attrition by Salary Band ────────────────────────────────────────────
SELECT
    Salary_Band,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary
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

-- ── 7. Attrition by Tenure Group ───────────────────────────────────────────
SELECT
    Tenure_Group,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM Fact_Employee
GROUP BY Tenure_Group
ORDER BY Tenure_Group;

-- ── 8. Attrition by Overtime ────────────────────────────────────────────────
SELECT
    a.Overtime_Category,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate,
    ROUND(AVG(a.Overtime_Hours), 1) AS Avg_Overtime_Hours
FROM Fact_Employee e
JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
GROUP BY a.Overtime_Category
ORDER BY
    CASE a.Overtime_Category
        WHEN 'Low' THEN 1
        WHEN 'Moderate' THEN 2
        WHEN 'High' THEN 3
        WHEN 'Very High' THEN 4
    END;

-- ── 9. Attrition by Job Satisfaction ────────────────────────────────────────
SELECT
    s.Job_Satisfaction,
    CASE s.Job_Satisfaction
        WHEN 1 THEN 'Very Low'
        WHEN 2 THEN 'Low'
        WHEN 3 THEN 'Medium'
        WHEN 4 THEN 'High'
        WHEN 5 THEN 'Very High'
    END AS Satisfaction_Label,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM Fact_Employee e
JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
GROUP BY s.Job_Satisfaction
ORDER BY s.Job_Satisfaction;

-- ── 10. Attrition Reasons Breakdown ─────────────────────────────────────────
SELECT
    Attrition_Reason,
    COUNT(*) AS Count,
    ROUND(
        CAST(COUNT(*) AS FLOAT) /
        SUM(COUNT(*)) OVER () * 100, 1
    ) AS Percentage
FROM Fact_Employee
WHERE Attrition = 'Yes' AND Attrition_Reason IS NOT NULL AND Attrition_Reason != ''
GROUP BY Attrition_Reason
ORDER BY Count DESC;

-- ── 11. High-Risk Employee Segments (CTE-based analysis) ────────────────────
WITH Employee_Risk AS (
    SELECT
        e.Employee_ID,
        e.Employee_Name,
        e.Department,
        e.Job_Role,
        e.Monthly_Salary,
        e.Salary_Band,
        e.Years_at_Company,
        e.Attrition,
        s.Job_Satisfaction,
        s.Work_Life_Balance,
        a.Overtime_Hours,
        p.Performance_Rating,
        p.Promotion_Last_5_Years,
        e.Flight_Risk_Score,
        e.Flight_Risk_Level,
        -- Composite risk factors count
        (CASE WHEN s.Job_Satisfaction <= 2 THEN 1 ELSE 0 END +
         CASE WHEN e.Salary_Band IN ('Low', 'Lower-Mid') THEN 1 ELSE 0 END +
         CASE WHEN a.Overtime_Hours > 40 THEN 1 ELSE 0 END +
         CASE WHEN s.Work_Life_Balance <= 2 THEN 1 ELSE 0 END +
         CASE WHEN p.Performance_Rating >= 4 AND p.Promotion_Last_5_Years = 0
              AND e.Years_at_Company > 3 THEN 1 ELSE 0 END
        ) AS Risk_Factor_Count
    FROM Fact_Employee e
    JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
    JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
    JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
)
SELECT
    Risk_Factor_Count,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM Employee_Risk
GROUP BY Risk_Factor_Count
ORDER BY Risk_Factor_Count;

-- ── 12. Department × Salary Band Attrition Matrix ──────────────────────────
SELECT
    Department,
    SUM(CASE WHEN Salary_Band = 'Low' AND Attrition = 'Yes' THEN 1 ELSE 0 END) AS Low_Attrition,
    SUM(CASE WHEN Salary_Band = 'Lower-Mid' AND Attrition = 'Yes' THEN 1 ELSE 0 END) AS LowerMid_Attrition,
    SUM(CASE WHEN Salary_Band = 'Mid' AND Attrition = 'Yes' THEN 1 ELSE 0 END) AS Mid_Attrition,
    SUM(CASE WHEN Salary_Band = 'Upper-Mid' AND Attrition = 'Yes' THEN 1 ELSE 0 END) AS UpperMid_Attrition,
    SUM(CASE WHEN Salary_Band = 'High' AND Attrition = 'Yes' THEN 1 ELSE 0 END) AS High_Attrition,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Total_Attrition
FROM Fact_Employee
GROUP BY Department
ORDER BY Total_Attrition DESC;

-- ── 13. Are High Performers Leaving? ────────────────────────────────────────
SELECT
    Is_High_Performer,
    COUNT(*) AS Total,
    SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS Left_Count,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate,
    ROUND(AVG(Monthly_Salary), 0) AS Avg_Salary
FROM Fact_Employee
GROUP BY Is_High_Performer;
