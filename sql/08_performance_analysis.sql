-- ============================================================================
-- HR ANALYTICS DASHBOARD — SQL SCRIPT 08: PERFORMANCE ANALYSIS
-- ============================================================================
-- Employee performance evaluation, training effectiveness, and promotion
-- analysis across organizational dimensions.
-- ============================================================================

-- ── 1. Performance Rating Distribution ──────────────────────────────────────
SELECT
    p.Performance_Rating,
    CASE p.Performance_Rating
        WHEN 1 THEN 'Needs Improvement'
        WHEN 2 THEN 'Below Average'
        WHEN 3 THEN 'Average'
        WHEN 4 THEN 'Above Average'
        WHEN 5 THEN 'Outstanding'
    END AS Rating_Label,
    COUNT(*) AS Employee_Count,
    ROUND(
        CAST(COUNT(*) AS FLOAT) / SUM(COUNT(*)) OVER () * 100, 1
    ) AS Percentage
FROM Fact_Performance p
GROUP BY p.Performance_Rating
ORDER BY p.Performance_Rating;

-- ── 2. Performance by Department ────────────────────────────────────────────
SELECT
    e.Department,
    COUNT(*) AS Employees,
    ROUND(AVG(p.Performance_Rating), 2) AS Avg_Rating,
    ROUND(
        CAST(SUM(CASE WHEN p.Performance_Rating >= 4 THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS High_Performer_Pct,
    ROUND(
        CAST(SUM(CASE WHEN p.Performance_Rating <= 2 THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Low_Performer_Pct,
    RANK() OVER (ORDER BY AVG(p.Performance_Rating) DESC) AS Perf_Rank
FROM Fact_Employee e
JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
GROUP BY e.Department
ORDER BY Avg_Rating DESC;

-- ── 3. Performance vs Salary ────────────────────────────────────────────────
SELECT
    p.Performance_Rating,
    COUNT(*) AS Employees,
    ROUND(AVG(e.Monthly_Salary), 0) AS Avg_Salary,
    ROUND(AVG(e.Salary_Hike_Percentage), 1) AS Avg_Hike,
    ROUND(AVG(e.Bonus), 0) AS Avg_Bonus
FROM Fact_Employee e
JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
GROUP BY p.Performance_Rating
ORDER BY p.Performance_Rating;

-- ── 4. Performance vs Attendance ────────────────────────────────────────────
SELECT
    p.Performance_Rating,
    COUNT(*) AS Employees,
    ROUND(AVG(a.Attendance_Percentage), 1) AS Avg_Attendance,
    ROUND(AVG(a.Days_Absent), 1) AS Avg_Absent_Days,
    ROUND(AVG(a.Overtime_Hours), 1) AS Avg_Overtime
FROM Fact_Performance p
JOIN Fact_Attendance a ON p.Employee_ID = a.Employee_ID
GROUP BY p.Performance_Rating
ORDER BY p.Performance_Rating;

-- ── 5. Performance vs Attrition ─────────────────────────────────────────────
SELECT
    p.Performance_Rating,
    COUNT(*) AS Total,
    SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS Attrition_Count,
    ROUND(
        CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM Fact_Employee e
JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
GROUP BY p.Performance_Rating
ORDER BY p.Performance_Rating;

-- ── 6. Performance Change Analysis ──────────────────────────────────────────
SELECT
    CASE
        WHEN p.Performance_Change > 0 THEN 'Improved'
        WHEN p.Performance_Change = 0 THEN 'Stable'
        WHEN p.Performance_Change < 0 THEN 'Declined'
    END AS Performance_Trend,
    COUNT(*) AS Employees,
    ROUND(
        CAST(COUNT(*) AS FLOAT) / SUM(COUNT(*)) OVER () * 100, 1
    ) AS Percentage,
    ROUND(
        CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM Fact_Employee e
JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
GROUP BY
    CASE
        WHEN p.Performance_Change > 0 THEN 'Improved'
        WHEN p.Performance_Change = 0 THEN 'Stable'
        WHEN p.Performance_Change < 0 THEN 'Declined'
    END;

-- ── 7. Training Hours Analysis ──────────────────────────────────────────────
SELECT
    e.Department,
    COUNT(*) AS Employees,
    ROUND(AVG(p.Training_Hours), 0) AS Avg_Training_Hours,
    ROUND(
        CAST(SUM(CASE WHEN p.Training_Completed = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Training_Completion_Rate,
    ROUND(AVG(p.Performance_Rating), 2) AS Avg_Performance
FROM Fact_Employee e
JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
GROUP BY e.Department
ORDER BY Training_Completion_Rate DESC;

-- ── 8. Training Completed vs Not Completed ──────────────────────────────────
SELECT
    p.Training_Completed,
    COUNT(*) AS Employees,
    ROUND(AVG(p.Performance_Rating), 2) AS Avg_Performance,
    ROUND(AVG(e.Monthly_Salary), 0) AS Avg_Salary,
    ROUND(
        CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM Fact_Employee e
JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
GROUP BY p.Training_Completed;

-- ── 9. Promotion Analysis ───────────────────────────────────────────────────
SELECT
    CASE WHEN p.Promotion_Last_5_Years = 1 THEN 'Promoted' ELSE 'Not Promoted' END AS Promotion_Status,
    COUNT(*) AS Employees,
    ROUND(AVG(p.Performance_Rating), 2) AS Avg_Performance,
    ROUND(AVG(e.Years_at_Company), 1) AS Avg_Tenure,
    ROUND(AVG(e.Monthly_Salary), 0) AS Avg_Salary,
    ROUND(AVG(s.Job_Satisfaction), 2) AS Avg_Satisfaction,
    ROUND(
        CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM Fact_Employee e
JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
GROUP BY CASE WHEN p.Promotion_Last_5_Years = 1 THEN 'Promoted' ELSE 'Not Promoted' END;

-- ── 10. High Performers Without Promotion (Frustrated Talent) ───────────────
SELECT
    e.Employee_ID,
    e.Employee_Name,
    e.Department,
    e.Job_Role,
    e.Job_Level,
    e.Years_at_Company,
    p.Performance_Rating,
    e.Monthly_Salary,
    s.Job_Satisfaction,
    e.Attrition,
    e.Flight_Risk_Level
FROM Fact_Employee e
JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
WHERE p.Performance_Rating >= 4
  AND p.Promotion_Last_5_Years = 0
  AND e.Years_at_Company >= 4
ORDER BY e.Flight_Risk_Score DESC, p.Performance_Rating DESC
LIMIT 25;

-- ── 11. Performance vs Satisfaction Matrix ──────────────────────────────────
SELECT
    p.Performance_Rating,
    s.Job_Satisfaction,
    COUNT(*) AS Employee_Count,
    ROUND(
        CAST(SUM(CASE WHEN e.Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM Fact_Employee e
JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
GROUP BY p.Performance_Rating, s.Job_Satisfaction
ORDER BY p.Performance_Rating, s.Job_Satisfaction;
