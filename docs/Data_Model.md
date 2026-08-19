# Data Model — HR Analytics Dashboard

This document describes the star-schema data model used for the HR Analytics Dashboard.

---

## Schema Overview

The data model follows a **star schema** design with one core fact table (Fact_Employee) that serves
as the central hub, along with supporting fact tables for specialized metrics and dimension tables
for reference data.

---

## Entity-Relationship Diagram

```mermaid
erDiagram
    Dim_Department ||--o{ Fact_Employee : "has"
    Dim_Department ||--o{ Dim_JobRole : "contains"
    Dim_Location ||--o{ Fact_Employee : "located_at"
    Dim_Education ||--o{ Fact_Employee : "education_level"
    Fact_Employee ||--|| Fact_Attendance : "has"
    Fact_Employee ||--|| Fact_Performance : "has"
    Fact_Employee ||--|| Fact_Satisfaction : "has"

    Dim_Department {
        int Department_ID PK
        varchar Department_Name
    }

    Dim_JobRole {
        int JobRole_ID PK
        varchar Job_Role
        int Department_ID FK
    }

    Dim_Location {
        int Location_ID PK
        varchar Location_Name
    }

    Dim_Education {
        int Education_ID PK
        varchar Education_Level
        int Education_Rank
    }

    Dim_Date {
        int Date_Key PK
        date Full_Date
        int Year
        int Quarter
        int Month
        varchar Month_Name
    }

    Fact_Employee {
        varchar Employee_ID PK
        varchar Employee_Name
        varchar Gender
        int Age
        varchar Department
        varchar Job_Role
        int Job_Level
        decimal Monthly_Salary
        decimal Annual_Salary
        varchar Salary_Band
        varchar Attrition
        date Hire_Date
        date Exit_Date
        varchar Flight_Risk_Level
    }

    Fact_Attendance {
        varchar Employee_ID PK_FK
        int Working_Days
        int Days_Present
        int Days_Absent
        int Leave_Days
        decimal Attendance_Percentage
        int Overtime_Hours
    }

    Fact_Performance {
        varchar Employee_ID PK_FK
        int Performance_Rating
        int Previous_Performance_Rating
        int Training_Hours
        varchar Training_Completed
        int Promotion_Last_5_Years
    }

    Fact_Satisfaction {
        varchar Employee_ID PK_FK
        int Job_Satisfaction
        int Work_Life_Balance
        int Environment_Satisfaction
        int Relationship_Satisfaction
        decimal Satisfaction_Index
    }
```

---

## Dimension Tables

### Dim_Department
| Column | Type | Description |
|--------|------|-------------|
| Department_ID | INTEGER (PK) | Unique department identifier |
| Department_Name | VARCHAR(50) | Department name (e.g., Engineering, Sales) |

**Values**: Sales, Engineering, Human Resources, Marketing, Finance, Operations, Customer Support, Research, Legal

---

### Dim_JobRole
| Column | Type | Description |
|--------|------|-------------|
| JobRole_ID | INTEGER (PK) | Unique job role identifier |
| Job_Role | VARCHAR(50) | Job role name |
| Department_ID | INTEGER (FK) | References Dim_Department |

**Cardinality**: Many-to-One with Dim_Department (many roles per department)

---

### Dim_Location
| Column | Type | Description |
|--------|------|-------------|
| Location_ID | INTEGER (PK) | Unique location identifier |
| Location_Name | VARCHAR(50) | Office location name |

**Values**: New York, San Francisco, Chicago, Austin, Seattle, Boston, Denver, Remote

---

### Dim_Education
| Column | Type | Description |
|--------|------|-------------|
| Education_ID | INTEGER (PK) | Unique education level identifier |
| Education_Level | VARCHAR(30) | Education level name |
| Education_Rank | INTEGER | Ordinal ranking (1=lowest) |

---

### Dim_Date
| Column | Type | Description |
|--------|------|-------------|
| Date_Key | INTEGER (PK) | Date key in YYYYMMDD format |
| Full_Date | DATE | Full date |
| Year / Quarter / Month / Day | INTEGER | Date components |

---

## Fact Tables

### Fact_Employee (Central Fact Table)
| Column | Type | Key | Description |
|--------|------|-----|-------------|
| Employee_ID | VARCHAR(10) | PK | Unique employee identifier |
| Department_ID | INTEGER | FK → Dim_Department | Department reference |
| All demographic, salary, status fields | Various | — | Core employee metrics |
| Attrition | VARCHAR(5) | — | Yes/No attrition flag |

---

### Fact_Attendance
| Column | Type | Key | Description |
|--------|------|-----|-------------|
| Employee_ID | VARCHAR(10) | PK, FK → Fact_Employee | Employee reference |
| All attendance fields | Various | — | Working days, present, absent, overtime |

**Relationship**: One-to-One with Fact_Employee

---

### Fact_Performance
| Column | Type | Key | Description |
|--------|------|-----|-------------|
| Employee_ID | VARCHAR(10) | PK, FK → Fact_Employee | Employee reference |
| All performance fields | Various | — | Ratings, training, promotions |

**Relationship**: One-to-One with Fact_Employee

---

### Fact_Satisfaction
| Column | Type | Key | Description |
|--------|------|-----|-------------|
| Employee_ID | VARCHAR(10) | PK, FK → Fact_Employee | Employee reference |
| All satisfaction fields | Various | — | Job, work-life, environment, relationship |

**Relationship**: One-to-One with Fact_Employee

---

## Relationships Summary

| From | To | Type | Key |
|------|----|------|-----|
| Fact_Employee | Dim_Department | Many-to-One | Department_ID |
| Fact_Employee | Dim_Location | Many-to-One | Location (name) |
| Fact_Employee | Dim_Education | Many-to-One | Education (name) |
| Fact_Employee | Fact_Attendance | One-to-One | Employee_ID |
| Fact_Employee | Fact_Performance | One-to-One | Employee_ID |
| Fact_Employee | Fact_Satisfaction | One-to-One | Employee_ID |
| Dim_JobRole | Dim_Department | Many-to-One | Department_ID |

---

## Power BI Implementation Notes

1. **Primary Table**: Use `Fact_Employee` as the primary fact table for most visuals
2. **Cross-filtering**: Set to "Both" between Fact tables and Dim tables for full interactivity
3. **Active Relationships**: Ensure only one active relationship exists between any two tables
4. **Calculated Columns**: Job_Level_Label, Age_Group, Tenure_Group are pre-calculated in the processed dataset
5. **Measures Table**: Create a dedicated `_Measures` table for all DAX measures (see `DAX_Measures.md`)
