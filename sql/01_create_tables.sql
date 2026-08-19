-- ============================================================================
-- HR ANALYTICS DASHBOARD — SQL SCRIPT 01: CREATE TABLES
-- ============================================================================
-- Creates the star-schema data model for the HR Analytics database.
-- Includes dimension tables and fact tables.
-- Database: HR_Analytics (SQLite / PostgreSQL / SQL Server compatible)
-- ============================================================================

-- ── Dimension Tables ────────────────────────────────────────────────────────

-- Dim_Department: Department reference table
CREATE TABLE IF NOT EXISTS Dim_Department (
    Department_ID       INTEGER PRIMARY KEY,
    Department_Name     VARCHAR(50) NOT NULL,
    Created_At          TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Dim_JobRole: Job role reference table
CREATE TABLE IF NOT EXISTS Dim_JobRole (
    JobRole_ID          INTEGER PRIMARY KEY,
    Job_Role            VARCHAR(50) NOT NULL,
    Department_ID       INTEGER,
    Created_At          TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (Department_ID) REFERENCES Dim_Department(Department_ID)
);

-- Dim_Location: Office locations
CREATE TABLE IF NOT EXISTS Dim_Location (
    Location_ID         INTEGER PRIMARY KEY,
    Location_Name       VARCHAR(50) NOT NULL,
    Created_At          TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Dim_Education: Education levels
CREATE TABLE IF NOT EXISTS Dim_Education (
    Education_ID        INTEGER PRIMARY KEY,
    Education_Level     VARCHAR(30) NOT NULL,
    Education_Rank      INTEGER,
    Created_At          TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Dim_Date: Date dimension for time-based analysis
CREATE TABLE IF NOT EXISTS Dim_Date (
    Date_Key            INTEGER PRIMARY KEY,   -- YYYYMMDD
    Full_Date           DATE NOT NULL,
    Year                INTEGER,
    Quarter             INTEGER,
    Month               INTEGER,
    Month_Name          VARCHAR(15),
    Day                 INTEGER,
    Day_of_Week         INTEGER,
    Day_Name            VARCHAR(15),
    Week_of_Year        INTEGER,
    Is_Weekend          BOOLEAN,
    Created_At          TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- ── Fact Tables ─────────────────────────────────────────────────────────────

-- Fact_Employee: Core employee fact table
CREATE TABLE IF NOT EXISTS Fact_Employee (
    Employee_ID             VARCHAR(10) PRIMARY KEY,
    Employee_Name           VARCHAR(100) NOT NULL,
    Gender                  VARCHAR(10),
    Age                     INTEGER,
    Age_Group               VARCHAR(10),
    Marital_Status          VARCHAR(15),
    Department_ID           INTEGER,
    Department              VARCHAR(50),
    Job_Role                VARCHAR(50),
    Job_Level               INTEGER,
    Job_Level_Label         VARCHAR(20),
    Education               VARCHAR(30),
    Years_at_Company        INTEGER,
    Total_Working_Years     INTEGER,
    Tenure_Group            VARCHAR(15),
    Experience_Level        VARCHAR(15),
    Hire_Date               DATE,
    Hire_Year               INTEGER,
    Employment_Status       VARCHAR(15),
    Work_Mode               VARCHAR(15),
    Employment_Type         VARCHAR(15),
    Manager                 VARCHAR(100),
    Location                VARCHAR(50),
    Monthly_Salary          DECIMAL(10, 2),
    Annual_Salary           DECIMAL(12, 2),
    Salary_Band             VARCHAR(15),
    Salary_Hike_Percentage  DECIMAL(5, 2),
    Bonus                   DECIMAL(10, 2),
    Satisfaction_Index      DECIMAL(4, 2),
    Flight_Risk_Score       DECIMAL(4, 1),
    Flight_Risk_Level       VARCHAR(10),
    Is_High_Performer       VARCHAR(5),
    Attrition               VARCHAR(5),
    Attrition_Reason        VARCHAR(50),
    Exit_Date               DATE,
    Exit_Year               INTEGER,
    Created_At              TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (Department_ID) REFERENCES Dim_Department(Department_ID)
);

-- Fact_Attendance: Employee attendance metrics
CREATE TABLE IF NOT EXISTS Fact_Attendance (
    Employee_ID             VARCHAR(10) PRIMARY KEY,
    Working_Days            INTEGER,
    Days_Present            INTEGER,
    Days_Absent             INTEGER,
    Leave_Days              INTEGER,
    Late_Days               INTEGER,
    Attendance_Percentage   DECIMAL(5, 2),
    Overtime_Hours          INTEGER,
    Overtime_Category       VARCHAR(15),
    Created_At              TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (Employee_ID) REFERENCES Fact_Employee(Employee_ID)
);

-- Fact_Performance: Employee performance metrics
CREATE TABLE IF NOT EXISTS Fact_Performance (
    Employee_ID                 VARCHAR(10) PRIMARY KEY,
    Performance_Rating          INTEGER,
    Previous_Performance_Rating INTEGER,
    Performance_Change          INTEGER,
    Training_Hours              INTEGER,
    Training_Completed          VARCHAR(5),
    Promotion_Last_5_Years      INTEGER,
    Created_At                  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (Employee_ID) REFERENCES Fact_Employee(Employee_ID)
);

-- Fact_Satisfaction: Employee satisfaction metrics
CREATE TABLE IF NOT EXISTS Fact_Satisfaction (
    Employee_ID                 VARCHAR(10) PRIMARY KEY,
    Job_Satisfaction            INTEGER,
    Work_Life_Balance           INTEGER,
    Environment_Satisfaction    INTEGER,
    Relationship_Satisfaction   INTEGER,
    Satisfaction_Index          DECIMAL(4, 2),
    Created_At                  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (Employee_ID) REFERENCES Fact_Employee(Employee_ID)
);

-- ── Indexes for Performance ─────────────────────────────────────────────────
CREATE INDEX IF NOT EXISTS idx_employee_dept ON Fact_Employee(Department);
CREATE INDEX IF NOT EXISTS idx_employee_attrition ON Fact_Employee(Attrition);
CREATE INDEX IF NOT EXISTS idx_employee_status ON Fact_Employee(Employment_Status);
CREATE INDEX IF NOT EXISTS idx_employee_hire_year ON Fact_Employee(Hire_Year);
CREATE INDEX IF NOT EXISTS idx_employee_salary_band ON Fact_Employee(Salary_Band);
CREATE INDEX IF NOT EXISTS idx_employee_job_level ON Fact_Employee(Job_Level);
CREATE INDEX IF NOT EXISTS idx_attendance_emp ON Fact_Attendance(Employee_ID);
CREATE INDEX IF NOT EXISTS idx_performance_emp ON Fact_Performance(Employee_ID);
CREATE INDEX IF NOT EXISTS idx_satisfaction_emp ON Fact_Satisfaction(Employee_ID);
