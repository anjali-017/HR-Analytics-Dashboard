# DAX Measures — HR Analytics Dashboard

This document contains all DAX measures required for the Power BI implementation
of the HR Analytics Dashboard.

---

## Workforce Measures

```dax
Total Employees = COUNTROWS(Fact_Employee)

Active Employees =
    CALCULATE(
        COUNTROWS(Fact_Employee),
        Fact_Employee[Attrition] = "No"
    )

Employees Exited =
    CALCULATE(
        COUNTROWS(Fact_Employee),
        Fact_Employee[Attrition] = "Yes"
    )

New Hires =
    CALCULATE(
        COUNTROWS(Fact_Employee),
        Fact_Employee[Hire_Year] = YEAR(TODAY())
    )

Average Tenure =
    AVERAGE(Fact_Employee[Years_at_Company])

Average Age =
    AVERAGE(Fact_Employee[Age])
```

---

## Attrition Measures

```dax
Attrition Rate =
    DIVIDE(
        CALCULATE(COUNTROWS(Fact_Employee), Fact_Employee[Attrition] = "Yes"),
        COUNTROWS(Fact_Employee),
        0
    )

Attrition Count =
    CALCULATE(COUNTROWS(Fact_Employee), Fact_Employee[Attrition] = "Yes")

Voluntary Attrition =
    CALCULATE(
        COUNTROWS(Fact_Employee),
        Fact_Employee[Attrition] = "Yes",
        NOT(Fact_Employee[Attrition_Reason] IN {"Laid Off"})
    )

Involuntary Attrition =
    CALCULATE(
        COUNTROWS(Fact_Employee),
        Fact_Employee[Attrition] = "Yes",
        Fact_Employee[Attrition_Reason] = "Laid Off"
    )

Department Attrition Rate =
    VAR _deptTotal = COUNTROWS(Fact_Employee)
    VAR _deptExited = CALCULATE(COUNTROWS(Fact_Employee), Fact_Employee[Attrition] = "Yes")
    RETURN DIVIDE(_deptExited, _deptTotal, 0)
```

---

## Salary Measures

```dax
Average Monthly Salary =
    AVERAGE(Fact_Employee[Monthly_Salary])

Median Monthly Salary =
    MEDIAN(Fact_Employee[Monthly_Salary])

Average Annual Salary =
    AVERAGE(Fact_Employee[Annual_Salary])

Salary Range =
    MAX(Fact_Employee[Monthly_Salary]) - MIN(Fact_Employee[Monthly_Salary])

Average Salary Hike =
    AVERAGE(Fact_Employee[Salary_Hike_Percentage])

Average Bonus =
    AVERAGE(Fact_Employee[Bonus])

Salary by Department =
    AVERAGEX(
        VALUES(Fact_Employee[Department]),
        AVERAGE(Fact_Employee[Monthly_Salary])
    )
```

---

## Attendance Measures

```dax
Average Attendance % =
    AVERAGE(Fact_Attendance[Attendance_Percentage])

Average Absence Days =
    AVERAGE(Fact_Attendance[Days_Absent])

Average Leave Days =
    AVERAGE(Fact_Attendance[Leave_Days])

Average Late Days =
    AVERAGE(Fact_Attendance[Late_Days])

Average Overtime Hours =
    AVERAGE(Fact_Attendance[Overtime_Hours])

High Overtime Count =
    CALCULATE(
        COUNTROWS(Fact_Attendance),
        Fact_Attendance[Overtime_Hours] > 40
    )
```

---

## Performance Measures

```dax
Average Performance Rating =
    AVERAGE(Fact_Performance[Performance_Rating])

High Performers % =
    DIVIDE(
        CALCULATE(COUNTROWS(Fact_Performance), Fact_Performance[Performance_Rating] >= 4),
        COUNTROWS(Fact_Performance),
        0
    )

Low Performers % =
    DIVIDE(
        CALCULATE(COUNTROWS(Fact_Performance), Fact_Performance[Performance_Rating] <= 2),
        COUNTROWS(Fact_Performance),
        0
    )

Training Completion Rate =
    DIVIDE(
        CALCULATE(COUNTROWS(Fact_Performance), Fact_Performance[Training_Completed] = "Yes"),
        COUNTROWS(Fact_Performance),
        0
    )

Average Training Hours =
    AVERAGE(Fact_Performance[Training_Hours])

Promotion Rate =
    DIVIDE(
        CALCULATE(COUNTROWS(Fact_Performance), Fact_Performance[Promotion_Last_5_Years] = 1),
        COUNTROWS(Fact_Performance),
        0
    )
```

---

## Satisfaction Measures

```dax
Average Job Satisfaction =
    AVERAGE(Fact_Satisfaction[Job_Satisfaction])

Average Work-Life Balance =
    AVERAGE(Fact_Satisfaction[Work_Life_Balance])

Average Environment Satisfaction =
    AVERAGE(Fact_Satisfaction[Environment_Satisfaction])

Average Relationship Satisfaction =
    AVERAGE(Fact_Satisfaction[Relationship_Satisfaction])

Average Overall Satisfaction =
    AVERAGE(Fact_Satisfaction[Satisfaction_Index])
```

---

## Conditional Formatting Measures

```dax
Attrition Rate Color =
    IF([Attrition Rate] > 0.30, "#EF4444",
       IF([Attrition Rate] > 0.20, "#F59E0B", "#10B981"))

Satisfaction Color =
    IF([Average Job Satisfaction] < 2.5, "#EF4444",
       IF([Average Job Satisfaction] < 3.5, "#F59E0B", "#10B981"))
```

---

## Usage Notes

1. These measures reference the star-schema tables defined in `sql/01_create_tables.sql`.
2. Import the processed dataset (`data/processed/hr_analytics_clean.csv`) into Power BI.
3. Create relationships as documented in `docs/Data_Model.md`.
4. Add these measures to the appropriate tables in the data model.
5. Use these measures in KPI cards, charts, and matrix visuals across all dashboard pages.
