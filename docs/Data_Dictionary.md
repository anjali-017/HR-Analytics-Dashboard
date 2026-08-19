# Data Dictionary — HR Analytics Dashboard

This document provides detailed descriptions for every column in the HR Analytics dataset.

---

## Employee Information

| Column | Data Type | Description | Example | Business Meaning | Derived? |
|--------|-----------|-------------|---------|------------------|----------|
| Employee_ID | VARCHAR(10) | Unique identifier for each employee | EMP0001 | Primary key for all employee records | No |
| Employee_Name | VARCHAR(100) | Full name of the employee | James Smith | Used for individual employee identification | No |
| Gender | VARCHAR(10) | Gender of the employee | Male, Female | Used for diversity analysis | No |
| Age | INTEGER | Current age in years | 35 | Used for demographic analysis | No |
| Marital_Status | VARCHAR(15) | Marital status | Single, Married, Divorced | Used for benefits and demographic analysis | No |
| Department | VARCHAR(50) | Department where employee works | Engineering | Key dimension for all departmental analysis | No |
| Job_Role | VARCHAR(50) | Specific job title/role | Software Engineer | Used for role-level analysis | No |
| Job_Level | INTEGER (1-5) | Seniority level | 3 | 1=Entry, 2=Junior, 3=Mid, 4=Senior, 5=Director | No |
| Education | VARCHAR(30) | Highest education level | Bachelor's Degree | Used for education-based analysis | No |
| Years_at_Company | INTEGER | Years of tenure at the company | 5 | Key metric for retention analysis | No |
| Total_Working_Years | INTEGER | Total years of professional experience | 12 | Used for experience-level analysis | No |

---

## Employment Information

| Column | Data Type | Description | Example | Business Meaning | Derived? |
|--------|-----------|-------------|---------|------------------|----------|
| Hire_Date | DATE | Date employee was hired | 2021-03-15 | Used for hiring trend analysis | No |
| Employment_Status | VARCHAR(15) | Current status | Active, Left | Indicates whether employee is still with company | No |
| Work_Mode | VARCHAR(15) | Working arrangement | On-site, Remote, Hybrid | Used for work mode analysis | No |
| Employment_Type | VARCHAR(15) | Type of employment | Full-time, Contract | Used for workforce composition analysis | No |
| Manager | VARCHAR(100) | Name of direct manager | Sarah Mitchell | Used for management-level analysis | No |
| Location | VARCHAR(50) | Office location | New York, Remote | Used for geographic workforce distribution | No |

---

## Salary Information

| Column | Data Type | Description | Example | Business Meaning | Derived? |
|--------|-----------|-------------|---------|------------------|----------|
| Monthly_Salary | DECIMAL | Monthly gross salary in USD | 8500 | Core compensation metric | No |
| Annual_Salary | DECIMAL | Annual salary (Monthly × 12) | 102000 | Used for annual compensation analysis | Calculated |
| Salary_Band | VARCHAR(15) | Salary classification | Low, Lower-Mid, Mid, Upper-Mid, High | Groups employees by compensation level | No |
| Salary_Hike_Percentage | DECIMAL | Last salary increase (%) | 12.5 | Used for compensation trend analysis | No |
| Bonus | DECIMAL | Annual bonus amount in USD | 5000 | Used for total compensation analysis | No |

---

## Performance Information

| Column | Data Type | Description | Example | Business Meaning | Derived? |
|--------|-----------|-------------|---------|------------------|----------|
| Performance_Rating | INTEGER (1-5) | Current performance rating | 4 | 1=Needs Improvement to 5=Outstanding | No |
| Previous_Performance_Rating | INTEGER (1-5) | Prior year performance rating | 3 | Used to track performance trends | No |
| Training_Hours | INTEGER | Annual training hours completed | 40 | Used for L&D analysis | No |
| Training_Completed | VARCHAR(5) | Whether training was completed | Yes, No | Used for training completion tracking | No |
| Promotion_Last_5_Years | INTEGER (0/1) | Whether promoted in last 5 years | 1 | Used for career growth analysis | No |

---

## Attendance Information

| Column | Data Type | Description | Example | Business Meaning | Derived? |
|--------|-----------|-------------|---------|------------------|----------|
| Working_Days | INTEGER | Total working days in the year | 248 | Denominator for attendance calculation | No |
| Days_Present | INTEGER | Number of days employee was present | 230 | Core attendance metric | No |
| Days_Absent | INTEGER | Unplanned absence days | 5 | Key absenteeism indicator | No |
| Leave_Days | INTEGER | Planned leave days taken | 13 | Used for leave utilization analysis | No |
| Late_Days | INTEGER | Number of days arrived late | 8 | Used for punctuality tracking | No |
| Attendance_Percentage | DECIMAL | (Days_Present / Working_Days) × 100 | 92.7 | Primary attendance KPI | Calculated |
| Overtime_Hours | INTEGER | Total overtime hours in the year | 25 | Used for workload and burnout analysis | No |

---

## Employee Satisfaction

| Column | Data Type | Description | Example | Business Meaning | Derived? |
|--------|-----------|-------------|---------|------------------|----------|
| Job_Satisfaction | INTEGER (1-5) | Satisfaction with current job | 4 | Core engagement metric | No |
| Work_Life_Balance | INTEGER (1-5) | Work-life balance rating | 3 | Key indicator for burnout risk | No |
| Environment_Satisfaction | INTEGER (1-5) | Workplace environment rating | 4 | Physical and cultural environment | No |
| Relationship_Satisfaction | INTEGER (1-5) | Workplace relationships rating | 3 | Team and manager relationships | No |

---

## Attrition

| Column | Data Type | Description | Example | Business Meaning | Derived? |
|--------|-----------|-------------|---------|------------------|----------|
| Attrition | VARCHAR(5) | Whether employee has left | Yes, No | Primary attrition flag | No |
| Attrition_Reason | VARCHAR(50) | Reason for leaving | Better Opportunity | Used for exit analysis (null for active) | No |
| Exit_Date | DATE | Date employee left | 2025-06-30 | Used for temporal attrition analysis (null for active) | No |

---

## Derived / Engineered Features

| Column | Data Type | Description | Formula | Business Meaning | Derived? |
|--------|-----------|-------------|---------|------------------|----------|
| Age_Group | VARCHAR(10) | Age bracket | Binned from Age | Used for demographic segmentation | Yes |
| Tenure_Group | VARCHAR(15) | Tenure bracket | Binned from Years_at_Company | Used for retention analysis by tenure | Yes |
| Experience_Level | VARCHAR(15) | Experience classification | Binned from Total_Working_Years | Entry/Junior/Mid/Senior/Expert | Yes |
| Overtime_Category | VARCHAR(15) | Overtime classification | Binned from Overtime_Hours | Low/Moderate/High/Very High | Yes |
| Salary_Per_Experience_Year | DECIMAL | Salary efficiency | Monthly_Salary / Total_Working_Years | Compensation relative to experience | Yes |
| Satisfaction_Index | DECIMAL | Overall satisfaction score | Avg of 4 satisfaction metrics | Composite satisfaction indicator | Yes |
| Performance_Change | INTEGER | Performance trend | Current - Previous Performance Rating | Tracks performance trajectory | Yes |
| Is_High_Performer | VARCHAR(5) | High performer flag | Performance_Rating >= 4 | Identifies top talent | Yes |
| Flight_Risk_Score | DECIMAL | Composite risk score | Weighted sum of risk factors | Predicts likelihood of leaving | Yes |
| Flight_Risk_Level | VARCHAR(10) | Risk classification | Binned from Flight_Risk_Score | Low/Medium/High risk categories | Yes |
| Hire_Year | INTEGER | Year of hiring | Extracted from Hire_Date | Used for hiring trend analysis | Yes |
| Hire_Month | INTEGER | Month of hiring | Extracted from Hire_Date | Used for seasonal hiring patterns | Yes |
| Exit_Year | INTEGER | Year of exit | Extracted from Exit_Date | Used for exit trend analysis | Yes |
| Job_Level_Label | VARCHAR(20) | Human-readable level name | Mapped from Job_Level | Entry/Junior/Mid-Level/Senior/Director | Yes |

---

## Data Notes

- **Records**: 1,200 employees
- **Features**: 55 columns (41 original + 14 engineered)
- **Attrition/Exit_Date**: Active employees have NULL values for Attrition_Reason and Exit_Date — this is expected, not missing data
- **Ratings**: All rating fields use a 1-5 scale
- **Salary**: All monetary values are in USD
- **Attendance**: Days_Present + Days_Absent + Leave_Days = Working_Days (mathematically consistent)
