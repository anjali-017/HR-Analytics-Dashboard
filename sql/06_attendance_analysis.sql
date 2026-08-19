-- ============================================================================
-- HR ANALYTICS DASHBOARD — SQL SCRIPT 06: ATTENDANCE ANALYSIS
-- ============================================================================
-- Analyzes attendance patterns, absenteeism, overtime, and their
-- relationships with performance and attrition.
-- ============================================================================

-- ── 1. Overall Attendance Summary ───────────────────────────────────────────
SELECT
    ROUND(AVG(a.Attendance_Percentage), 1) AS Avg_Attendance_Pct,
    MIN(a.Attendance_Percentage) AS Min_Attendance,
    MAX(a.Attendance_Percentage) AS Max_Attendance,
    ROUND(AVG(a.Days_Absent), 1) AS Avg_Absent_Days,
    ROUND(AVG(a.Leave_Days), 1) AS Avg_Leave_Days,
    ROUND(AVG(a.Late_Days), 1) AS Avg_Late_Days,
    ROUND(AVG(a.Overtime_Hours), 1) AS Avg_Overtime_Hours
FROM Fact_Attendance a;

-- ── 2. Attendance by Department ─────────────────────────────────────────────
SELECT
    e.Department,
    COUNT(*) AS Employee_Count,
    ROUND(AVG(a.Attendance_Percentage), 1) AS Avg_Attendance,
    ROUND(AVG(a.Days_Absent), 1) AS Avg_Absent_Days,
    ROUND(AVG(a.Leave_Days), 1) AS Avg_Leave_Days,
    ROUND(AVG(a.Overtime_Hours), 1) AS Avg_Overtime,
    ROUND(AVG(a.Late_Days), 1) AS Avg_Late_Days,
    RANK() OVER (ORDER BY AVG(a.Attendance_Percentage)) AS Attendance_Rank
FROM Fact_Employee e
JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
GROUP BY e.Department
ORDER BY Avg_Attendance;

-- ── 3. Attendance by Job Role ───────────────────────────────────────────────
SELECT
    e.Job_Role,
    e.Department,
    COUNT(*) AS Employee_Count,
    ROUND(AVG(a.Attendance_Percentage), 1) AS Avg_Attendance,
    ROUND(AVG(a.Days_Absent), 1) AS Avg_Absent_Days,
    ROUND(AVG(a.Overtime_Hours), 1) AS Avg_Overtime
FROM Fact_Employee e
JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
GROUP BY e.Job_Role, e.Department
HAVING COUNT(*) >= 5
ORDER BY Avg_Attendance;

-- ── 4. Attendance vs Performance ────────────────────────────────────────────
SELECT
    p.Performance_Rating,
    COUNT(*) AS Employee_Count,
    ROUND(AVG(a.Attendance_Percentage), 1) AS Avg_Attendance,
    ROUND(AVG(a.Days_Absent), 1) AS Avg_Absent_Days,
    ROUND(AVG(a.Overtime_Hours), 1) AS Avg_Overtime
FROM Fact_Performance p
JOIN Fact_Attendance a ON p.Employee_ID = a.Employee_ID
GROUP BY p.Performance_Rating
ORDER BY p.Performance_Rating;

-- ── 5. Attendance vs Attrition ──────────────────────────────────────────────
SELECT
    e.Attrition,
    COUNT(*) AS Employee_Count,
    ROUND(AVG(a.Attendance_Percentage), 1) AS Avg_Attendance,
    ROUND(AVG(a.Days_Absent), 1) AS Avg_Absent_Days,
    ROUND(AVG(a.Leave_Days), 1) AS Avg_Leave_Days,
    ROUND(AVG(a.Overtime_Hours), 1) AS Avg_Overtime
FROM Fact_Employee e
JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
GROUP BY e.Attrition;

-- ── 6. Overtime vs Attrition (detailed) ─────────────────────────────────────
SELECT
    a.Overtime_Category,
    e.Attrition,
    COUNT(*) AS Employee_Count,
    ROUND(AVG(a.Overtime_Hours), 1) AS Avg_OT_Hours,
    ROUND(AVG(a.Attendance_Percentage), 1) AS Avg_Attendance
FROM Fact_Employee e
JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
GROUP BY a.Overtime_Category, e.Attrition
ORDER BY
    CASE a.Overtime_Category
        WHEN 'Low' THEN 1
        WHEN 'Moderate' THEN 2
        WHEN 'High' THEN 3
        WHEN 'Very High' THEN 4
    END,
    e.Attrition;

-- ── 7. Employees with Unusually Low Attendance ──────────────────────────────
WITH AttendanceStats AS (
    SELECT
        AVG(Attendance_Percentage) AS Mean_Att,
        AVG(Attendance_Percentage) - 2 * COALESCE(
            SQRT(SUM((Attendance_Percentage - (SELECT AVG(Attendance_Percentage) FROM Fact_Attendance))
                 * (Attendance_Percentage - (SELECT AVG(Attendance_Percentage) FROM Fact_Attendance)))
                 / (COUNT(*) - 1)),
            0
        ) AS Low_Threshold
    FROM Fact_Attendance
)
SELECT
    e.Employee_ID,
    e.Employee_Name,
    e.Department,
    e.Job_Role,
    a.Attendance_Percentage,
    a.Days_Absent,
    a.Leave_Days,
    a.Late_Days,
    e.Attrition
FROM Fact_Employee e
JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
WHERE a.Attendance_Percentage < (SELECT Mean_Att - 10 FROM AttendanceStats)
ORDER BY a.Attendance_Percentage ASC
LIMIT 20;

-- ── 8. Employees with High Overtime ─────────────────────────────────────────
SELECT
    e.Employee_ID,
    e.Employee_Name,
    e.Department,
    e.Job_Role,
    a.Overtime_Hours,
    a.Attendance_Percentage,
    s.Job_Satisfaction,
    s.Work_Life_Balance,
    e.Attrition
FROM Fact_Employee e
JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
JOIN Fact_Satisfaction s ON e.Employee_ID = s.Employee_ID
WHERE a.Overtime_Hours > 50
ORDER BY a.Overtime_Hours DESC;

-- ── 9. Late Arrivals Analysis by Department ─────────────────────────────────
SELECT
    e.Department,
    COUNT(*) AS Total_Employees,
    SUM(CASE WHEN a.Late_Days > 10 THEN 1 ELSE 0 END) AS Frequently_Late,
    ROUND(
        CAST(SUM(CASE WHEN a.Late_Days > 10 THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Frequently_Late_Pct,
    ROUND(AVG(a.Late_Days), 1) AS Avg_Late_Days
FROM Fact_Employee e
JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
GROUP BY e.Department
ORDER BY Avg_Late_Days DESC;

-- ── 10. Attendance Quartile Analysis ────────────────────────────────────────
WITH AttendanceQuartiles AS (
    SELECT
        e.Employee_ID,
        e.Department,
        e.Attrition,
        a.Attendance_Percentage,
        p.Performance_Rating,
        NTILE(4) OVER (ORDER BY a.Attendance_Percentage) AS Attendance_Quartile
    FROM Fact_Employee e
    JOIN Fact_Attendance a ON e.Employee_ID = a.Employee_ID
    JOIN Fact_Performance p ON e.Employee_ID = p.Employee_ID
)
SELECT
    Attendance_Quartile,
    CASE Attendance_Quartile
        WHEN 1 THEN 'Bottom 25%'
        WHEN 2 THEN '25-50%'
        WHEN 3 THEN '50-75%'
        WHEN 4 THEN 'Top 25%'
    END AS Quartile_Label,
    COUNT(*) AS Employee_Count,
    ROUND(AVG(Attendance_Percentage), 1) AS Avg_Attendance,
    ROUND(AVG(Performance_Rating), 2) AS Avg_Performance,
    ROUND(
        CAST(SUM(CASE WHEN Attrition = 'Yes' THEN 1 ELSE 0 END) AS FLOAT) /
        COUNT(*) * 100, 1
    ) AS Attrition_Rate
FROM AttendanceQuartiles
GROUP BY Attendance_Quartile
ORDER BY Attendance_Quartile;
