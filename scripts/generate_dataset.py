"""
HR Analytics Dashboard — Synthetic Dataset Generator
=====================================================
Generates a realistic HR dataset with 1,200 employees containing logical
relationships between fields (salary~experience, attrition~satisfaction, etc.)

Author : HR Analytics Project
Created: 2026-08-19
Output : data/raw/hr_employee_data.csv
"""

import os
import random
import numpy as np
import pandas as pd
from datetime import datetime, timedelta

# ── Reproducibility ──────────────────────────────────────────────────────────
SEED = 42
random.seed(SEED)
np.random.seed(SEED)

NUM_EMPLOYEES = 1200

# ── Reference Data ───────────────────────────────────────────────────────────

DEPARTMENTS = {
    'Sales':            {'weight': 0.18, 'roles': ['Sales Executive', 'Sales Representative', 'Sales Manager', 'Account Manager']},
    'Engineering':      {'weight': 0.20, 'roles': ['Software Engineer', 'Data Engineer', 'DevOps Engineer', 'QA Engineer', 'Engineering Manager']},
    'Human Resources':  {'weight': 0.08, 'roles': ['HR Coordinator', 'HR Manager', 'Recruiter', 'HR Business Partner']},
    'Marketing':        {'weight': 0.10, 'roles': ['Marketing Analyst', 'Content Strategist', 'Marketing Manager', 'Brand Manager']},
    'Finance':          {'weight': 0.09, 'roles': ['Financial Analyst', 'Accountant', 'Finance Manager', 'Auditor']},
    'Operations':       {'weight': 0.12, 'roles': ['Operations Analyst', 'Operations Manager', 'Supply Chain Analyst', 'Logistics Coordinator']},
    'Customer Support': {'weight': 0.10, 'roles': ['Support Specialist', 'Support Manager', 'Technical Support', 'Customer Success Manager']},
    'Research':         {'weight': 0.07, 'roles': ['Research Scientist', 'Research Analyst', 'Lab Technician', 'Research Manager']},
    'Legal':            {'weight': 0.06, 'roles': ['Legal Counsel', 'Compliance Officer', 'Paralegal', 'Legal Manager']},
}

EDUCATION_LEVELS = ['High School', 'Associate Degree', "Bachelor's Degree", "Master's Degree", 'PhD']
EDUCATION_WEIGHTS = [0.08, 0.10, 0.45, 0.30, 0.07]

GENDERS = ['Male', 'Female']
GENDER_WEIGHTS = [0.55, 0.45]

MARITAL_STATUSES = ['Single', 'Married', 'Divorced']
MARITAL_WEIGHTS = [0.35, 0.52, 0.13]

LOCATIONS = ['New York', 'San Francisco', 'Chicago', 'Austin', 'Seattle', 'Boston', 'Denver', 'Remote']
LOCATION_WEIGHTS = [0.18, 0.15, 0.12, 0.12, 0.10, 0.08, 0.07, 0.18]

WORK_MODES = ['On-site', 'Remote', 'Hybrid']
WORK_MODE_WEIGHTS = [0.35, 0.30, 0.35]

EMPLOYMENT_TYPES = ['Full-time', 'Contract']
EMPLOYMENT_TYPE_WEIGHTS = [0.88, 0.12]

ATTRITION_REASONS = [
    'Better Opportunity', 'Work-Life Balance', 'Compensation',
    'Career Growth', 'Relocation', 'Management Issues',
    'Personal Reasons', 'Retirement', 'Laid Off', 'Health Issues'
]

FIRST_NAMES_M = [
    'James', 'Robert', 'Michael', 'David', 'William', 'Richard', 'Joseph',
    'Thomas', 'Christopher', 'Daniel', 'Matthew', 'Anthony', 'Mark', 'Steven',
    'Andrew', 'Paul', 'Joshua', 'Kenneth', 'Kevin', 'Brian', 'George',
    'Timothy', 'Ronald', 'Jason', 'Edward', 'Ryan', 'Jacob', 'Gary',
    'Nicholas', 'Eric', 'Jonathan', 'Stephen', 'Larry', 'Justin', 'Scott',
    'Brandon', 'Benjamin', 'Samuel', 'Raymond', 'Gregory', 'Frank', 'Patrick',
    'Alexander', 'Jack', 'Dennis', 'Jerry', 'Tyler', 'Aaron', 'Jose', 'Nathan',
    'Henry', 'Peter', 'Douglas', 'Zachary', 'Kyle', 'Noah', 'Ethan', 'Jeremy',
    'Walter', 'Christian', 'Keith', 'Roger', 'Terry', 'Austin', 'Sean',
    'Gerald', 'Carl', 'Harold', 'Dylan', 'Arthur', 'Lawrence', 'Jordan',
    'Jesse', 'Bryan', 'Billy', 'Bruce', 'Gabriel', 'Joe', 'Logan', 'Albert',
    'Willie', 'Alan', 'Eugene', 'Russell', 'Vincent', 'Philip', 'Bobby',
    'Johnny', 'Bradley', 'Roy', 'Ralph', 'Eugene', 'Randy', 'Wayne', 'Elijah',
    'Carlos', 'Luis', 'Omar', 'Raj', 'Wei', 'Hiroshi'
]

FIRST_NAMES_F = [
    'Mary', 'Patricia', 'Jennifer', 'Linda', 'Barbara', 'Elizabeth', 'Susan',
    'Jessica', 'Sarah', 'Karen', 'Lisa', 'Nancy', 'Betty', 'Margaret',
    'Sandra', 'Ashley', 'Dorothy', 'Kimberly', 'Emily', 'Donna', 'Michelle',
    'Carol', 'Amanda', 'Melissa', 'Deborah', 'Stephanie', 'Rebecca', 'Sharon',
    'Laura', 'Cynthia', 'Kathleen', 'Amy', 'Angela', 'Shirley', 'Anna',
    'Brenda', 'Pamela', 'Emma', 'Nicole', 'Helen', 'Samantha', 'Katherine',
    'Christine', 'Debra', 'Rachel', 'Carolyn', 'Janet', 'Catherine', 'Maria',
    'Heather', 'Diane', 'Ruth', 'Julie', 'Olivia', 'Joyce', 'Virginia',
    'Victoria', 'Kelly', 'Lauren', 'Christina', 'Joan', 'Evelyn', 'Judith',
    'Megan', 'Andrea', 'Cheryl', 'Hannah', 'Jacqueline', 'Martha', 'Gloria',
    'Teresa', 'Ann', 'Sara', 'Madison', 'Frances', 'Kathryn', 'Janice',
    'Jean', 'Abigail', 'Alice', 'Judy', 'Sophia', 'Grace', 'Denise', 'Amber',
    'Doris', 'Marilyn', 'Danielle', 'Beverly', 'Isabella', 'Theresa', 'Diana',
    'Natalie', 'Brittany', 'Charlotte', 'Marie', 'Kayla', 'Priya', 'Mei', 'Yuki'
]

LAST_NAMES = [
    'Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller',
    'Davis', 'Rodriguez', 'Martinez', 'Hernandez', 'Lopez', 'Gonzalez',
    'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin',
    'Lee', 'Perez', 'Thompson', 'White', 'Harris', 'Sanchez', 'Clark',
    'Ramirez', 'Lewis', 'Robinson', 'Walker', 'Young', 'Allen', 'King',
    'Wright', 'Scott', 'Torres', 'Nguyen', 'Hill', 'Flores', 'Green',
    'Adams', 'Nelson', 'Baker', 'Hall', 'Rivera', 'Campbell', 'Mitchell',
    'Carter', 'Roberts', 'Gomez', 'Phillips', 'Evans', 'Turner', 'Diaz',
    'Parker', 'Cruz', 'Edwards', 'Collins', 'Reyes', 'Stewart', 'Morris',
    'Morales', 'Murphy', 'Cook', 'Rogers', 'Gutierrez', 'Ortiz', 'Morgan',
    'Cooper', 'Peterson', 'Bailey', 'Reed', 'Kelly', 'Howard', 'Ramos',
    'Kim', 'Cox', 'Ward', 'Richardson', 'Watson', 'Brooks', 'Chavez',
    'Wood', 'James', 'Bennett', 'Gray', 'Mendoza', 'Ruiz', 'Hughes',
    'Price', 'Alvarez', 'Castillo', 'Sanders', 'Patel', 'Myers', 'Long',
    'Ross', 'Foster', 'Jimenez', 'Powell', 'Jenkins', 'Perry', 'Russell',
    'Sullivan', 'Bell', 'Coleman', 'Butler', 'Henderson', 'Barnes', 'Gonzales',
    'Fisher', 'Vasquez', 'Simmons', 'Griffin', 'Sharma', 'Chen', 'Tanaka'
]

MANAGER_POOL = [
    'Sarah Mitchell', 'James Cooper', 'Michael Chen', 'Linda Patel',
    'Robert Anderson', 'Jennifer Martinez', 'David Wilson', 'Emily Thompson',
    'Christopher Lee', 'Amanda Garcia', 'Daniel Brown', 'Jessica Taylor',
    'Matthew Harris', 'Laura Robinson', 'Andrew Clark', 'Michelle Lewis',
    'William Scott', 'Rachel Adams', 'Joseph Turner', 'Nicole Baker'
]

# ── Salary Base by Department & Job Level ────────────────────────────────────
# Monthly salary base (USD) by job level (1-5)
SALARY_BASE = {
    1: (3000, 4500),    # Entry level
    2: (4500, 6500),    # Junior
    3: (6500, 9500),    # Mid-level
    4: (9500, 13000),   # Senior
    5: (13000, 20000),  # Director/Lead
}

DEPT_SALARY_MULTIPLIER = {
    'Engineering': 1.20, 'Research': 1.15, 'Finance': 1.10,
    'Legal': 1.10, 'Sales': 1.05, 'Marketing': 1.00,
    'Operations': 0.95, 'Human Resources': 0.95, 'Customer Support': 0.90,
}


def generate_employee(emp_id: int) -> dict:
    """Generate a single employee record with realistic field relationships."""

    # ── Demographics ─────────────────────────────────────────────────────
    gender = random.choices(GENDERS, weights=GENDER_WEIGHTS)[0]
    first_names = FIRST_NAMES_M if gender == 'Male' else FIRST_NAMES_F
    first_name = random.choice(first_names)
    last_name = random.choice(LAST_NAMES)
    employee_name = f"{first_name} {last_name}"

    age = int(np.clip(np.random.normal(36, 10), 21, 62))
    marital_status = random.choices(MARITAL_STATUSES, weights=MARITAL_WEIGHTS)[0]
    education = random.choices(EDUCATION_LEVELS, weights=EDUCATION_WEIGHTS)[0]
    location = random.choices(LOCATIONS, weights=LOCATION_WEIGHTS)[0]
    work_mode = random.choices(WORK_MODES, weights=WORK_MODE_WEIGHTS)[0]
    if location == 'Remote':
        work_mode = 'Remote'
    employment_type = random.choices(EMPLOYMENT_TYPES, weights=EMPLOYMENT_TYPE_WEIGHTS)[0]

    # ── Department & Role ────────────────────────────────────────────────
    dept_names = list(DEPARTMENTS.keys())
    dept_weights = [DEPARTMENTS[d]['weight'] for d in dept_names]
    department = random.choices(dept_names, weights=dept_weights)[0]
    job_role = random.choice(DEPARTMENTS[department]['roles'])

    # ── Experience & Tenure ──────────────────────────────────────────────
    max_working_years = age - 20
    total_working_years = int(np.clip(np.random.normal(max_working_years * 0.6, 4), 0, max_working_years))
    total_working_years = max(0, total_working_years)
    years_at_company = int(np.clip(np.random.exponential(5), 0, min(total_working_years, 25)))

    # Job level correlates with experience
    if total_working_years <= 2:
        job_level = 1
    elif total_working_years <= 6:
        job_level = random.choices([1, 2, 3], weights=[0.2, 0.6, 0.2])[0]
    elif total_working_years <= 12:
        job_level = random.choices([2, 3, 4], weights=[0.15, 0.55, 0.30])[0]
    elif total_working_years <= 20:
        job_level = random.choices([3, 4, 5], weights=[0.20, 0.50, 0.30])[0]
    else:
        job_level = random.choices([3, 4, 5], weights=[0.10, 0.40, 0.50])[0]

    # ── Hire Date & Employment Status ────────────────────────────────────
    reference_date = datetime(2026, 6, 30)
    hire_date = reference_date - timedelta(days=int(years_at_company * 365.25 + random.randint(-60, 60)))
    hire_date = max(hire_date, datetime(2000, 1, 1))

    manager = random.choice(MANAGER_POOL)

    # ── Salary ───────────────────────────────────────────────────────────
    sal_low, sal_high = SALARY_BASE[job_level]
    multiplier = DEPT_SALARY_MULTIPLIER.get(department, 1.0)

    # Experience adds a premium
    experience_premium = 1 + (total_working_years * 0.008)
    # Education premium
    edu_premium = {'High School': 0.90, 'Associate Degree': 0.95,
                   "Bachelor's Degree": 1.00, "Master's Degree": 1.08, 'PhD': 1.15}
    ed_mult = edu_premium.get(education, 1.0)

    monthly_salary = int(np.random.uniform(sal_low, sal_high) * multiplier * experience_premium * ed_mult)
    monthly_salary = int(round(monthly_salary / 50) * 50)  # Round to nearest 50
    annual_salary = monthly_salary * 12

    # Salary band
    if monthly_salary < 4000:
        salary_band = 'Low'
    elif monthly_salary < 6500:
        salary_band = 'Lower-Mid'
    elif monthly_salary < 9500:
        salary_band = 'Mid'
    elif monthly_salary < 13000:
        salary_band = 'Upper-Mid'
    else:
        salary_band = 'High'

    salary_hike_pct = round(np.clip(np.random.normal(12, 5), 0, 25), 1)
    bonus = int(monthly_salary * np.random.uniform(0.5, 2.5))

    # ── Performance ──────────────────────────────────────────────────────
    # Slightly correlated with tenure and job level
    perf_mean = 3.0 + (job_level * 0.1) + (years_at_company * 0.02)
    performance_rating = int(np.clip(np.random.normal(perf_mean, 0.8), 1, 5))
    prev_perf_mean = performance_rating + np.random.normal(0, 0.5)
    previous_performance_rating = int(np.clip(prev_perf_mean, 1, 5))

    training_hours = int(np.clip(np.random.normal(40, 20), 0, 120))
    training_completed = 'Yes' if training_hours >= 20 and random.random() < 0.80 else 'No'
    promotion_last_5_years = 1 if (job_level >= 3 and years_at_company >= 3 and
                                    performance_rating >= 4 and random.random() < 0.35) else 0

    # ── Attendance ───────────────────────────────────────────────────────
    working_days = random.choice([240, 245, 248, 250, 252])
    leave_days = int(np.clip(np.random.exponential(8), 0, 30))
    absent_days = int(np.clip(np.random.exponential(4), 0, 20))
    late_days = int(np.clip(np.random.exponential(5), 0, 30))
    days_present = working_days - leave_days - absent_days
    days_present = max(days_present, int(working_days * 0.70))  # Floor at 70%
    # Recalculate to be consistent
    absent_days = working_days - days_present - leave_days
    if absent_days < 0:
        leave_days = max(0, leave_days + absent_days)
        absent_days = 0
    attendance_pct = round((days_present / working_days) * 100, 1)

    overtime_hours = int(np.clip(np.random.exponential(15), 0, 80))
    # Some departments have more overtime
    if department in ['Sales', 'Customer Support', 'Engineering']:
        overtime_hours = int(overtime_hours * 1.3)
    overtime_hours = min(overtime_hours, 80)

    # ── Satisfaction ─────────────────────────────────────────────────────
    # Base satisfaction influenced by salary, overtime, workload
    sat_base = 3.0
    if salary_band in ['Low', 'Lower-Mid']:
        sat_base -= 0.3
    if overtime_hours > 40:
        sat_base -= 0.4
    if performance_rating >= 4 and promotion_last_5_years == 0 and years_at_company > 5:
        sat_base -= 0.3  # Frustrated high performers

    job_satisfaction = int(np.clip(np.random.normal(sat_base, 0.9), 1, 5))
    work_life_balance = int(np.clip(np.random.normal(sat_base + (0.3 if overtime_hours < 20 else -0.3), 0.8), 1, 5))
    environment_satisfaction = int(np.clip(np.random.normal(3.2, 0.9), 1, 5))
    relationship_satisfaction = int(np.clip(np.random.normal(3.3, 0.8), 1, 5))

    # ── Attrition ────────────────────────────────────────────────────────
    # Probability of attrition influenced by multiple factors
    attrition_prob = 0.12  # base ~12%

    # Low satisfaction increases attrition
    if job_satisfaction <= 2:
        attrition_prob += 0.15
    elif job_satisfaction == 3:
        attrition_prob += 0.03

    # Low salary increases attrition
    if salary_band == 'Low':
        attrition_prob += 0.10
    elif salary_band == 'Lower-Mid':
        attrition_prob += 0.05

    # High overtime increases attrition
    if overtime_hours > 50:
        attrition_prob += 0.12
    elif overtime_hours > 35:
        attrition_prob += 0.06

    # Low work-life balance increases attrition
    if work_life_balance <= 2:
        attrition_prob += 0.10

    # Short tenure (<2 years) slightly higher attrition
    if years_at_company < 2:
        attrition_prob += 0.05

    # Long tenure reduces attrition
    if years_at_company > 10:
        attrition_prob -= 0.08

    # Young employees more likely to leave
    if age < 30:
        attrition_prob += 0.04

    # No promotion for long-tenured high performers
    if performance_rating >= 4 and promotion_last_5_years == 0 and years_at_company > 5:
        attrition_prob += 0.08

    # Contract employees
    if employment_type == 'Contract':
        attrition_prob += 0.10

    # Clamp probability
    attrition_prob = np.clip(attrition_prob, 0.03, 0.65)

    attrition = 'Yes' if random.random() < attrition_prob else 'No'

    # Employment status
    if attrition == 'Yes':
        employment_status = 'Left'
        # Exit date: random point in last 2 years
        exit_date = reference_date - timedelta(days=random.randint(1, 730))
        exit_date = max(exit_date, hire_date + timedelta(days=90))
        exit_date_str = exit_date.strftime('%Y-%m-%d')

        # Weighted attrition reasons based on factors
        reason_weights = [1.0] * len(ATTRITION_REASONS)
        if salary_band in ['Low', 'Lower-Mid']:
            reason_weights[2] = 3.0   # Compensation
            reason_weights[0] = 2.0   # Better Opportunity
        if overtime_hours > 40:
            reason_weights[1] = 3.0   # Work-Life Balance
        if job_satisfaction <= 2:
            reason_weights[5] = 2.5   # Management Issues
            reason_weights[3] = 2.0   # Career Growth
        if age > 55:
            reason_weights[7] = 5.0   # Retirement
        attrition_reason = random.choices(ATTRITION_REASONS, weights=reason_weights)[0]
    else:
        employment_status = 'Active'
        exit_date_str = ''
        attrition_reason = ''

    return {
        'Employee_ID': f'EMP{emp_id:04d}',
        'Employee_Name': employee_name,
        'Gender': gender,
        'Age': age,
        'Marital_Status': marital_status,
        'Department': department,
        'Job_Role': job_role,
        'Job_Level': job_level,
        'Education': education,
        'Years_at_Company': years_at_company,
        'Total_Working_Years': total_working_years,
        'Hire_Date': hire_date.strftime('%Y-%m-%d'),
        'Employment_Status': employment_status,
        'Work_Mode': work_mode,
        'Employment_Type': employment_type,
        'Manager': manager,
        'Location': location,
        'Monthly_Salary': monthly_salary,
        'Annual_Salary': annual_salary,
        'Salary_Band': salary_band,
        'Salary_Hike_Percentage': salary_hike_pct,
        'Bonus': bonus,
        'Performance_Rating': performance_rating,
        'Previous_Performance_Rating': previous_performance_rating,
        'Training_Hours': training_hours,
        'Training_Completed': training_completed,
        'Promotion_Last_5_Years': promotion_last_5_years,
        'Working_Days': working_days,
        'Days_Present': days_present,
        'Days_Absent': absent_days,
        'Leave_Days': leave_days,
        'Late_Days': late_days,
        'Attendance_Percentage': attendance_pct,
        'Overtime_Hours': overtime_hours,
        'Job_Satisfaction': job_satisfaction,
        'Work_Life_Balance': work_life_balance,
        'Environment_Satisfaction': environment_satisfaction,
        'Relationship_Satisfaction': relationship_satisfaction,
        'Attrition': attrition,
        'Attrition_Reason': attrition_reason,
        'Exit_Date': exit_date_str,
    }


def main():
    """Generate the complete HR dataset."""
    print("=" * 60)
    print("HR ANALYTICS — DATASET GENERATOR")
    print("=" * 60)

    # Generate employees
    print(f"\nGenerating {NUM_EMPLOYEES} employee records...")
    employees = [generate_employee(i + 1) for i in range(NUM_EMPLOYEES)]
    df = pd.DataFrame(employees)

    # ── Summary Statistics ───────────────────────────────────────────────
    print(f"\n{'─' * 40}")
    print(f"Total Employees   : {len(df)}")
    print(f"Active Employees  : {len(df[df['Attrition'] == 'No'])}")
    print(f"Employees Left    : {len(df[df['Attrition'] == 'Yes'])}")
    print(f"Attrition Rate    : {(df['Attrition'] == 'Yes').mean() * 100:.1f}%")
    print(f"Avg Monthly Salary: ${df['Monthly_Salary'].mean():,.0f}")
    print(f"Avg Age           : {df['Age'].mean():.1f}")
    print(f"Avg Tenure        : {df['Years_at_Company'].mean():.1f} years")
    print(f"Avg Attendance %  : {df['Attendance_Percentage'].mean():.1f}%")
    print(f"Avg Performance   : {df['Performance_Rating'].mean():.2f}")
    print(f"Avg Satisfaction  : {df['Job_Satisfaction'].mean():.2f}")
    print(f"{'─' * 40}")
    print("\nDepartment Distribution:")
    print(df['Department'].value_counts().to_string())
    print(f"\nGender Distribution:")
    print(df['Gender'].value_counts().to_string())

    # ── Save Raw Data ────────────────────────────────────────────────────
    raw_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data', 'raw')
    os.makedirs(raw_dir, exist_ok=True)
    output_path = os.path.join(raw_dir, 'hr_employee_data.csv')
    df.to_csv(output_path, index=False)
    print(f"\n✅ Dataset saved to: {output_path}")
    print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns")

    # Also save as Excel for Power BI
    excel_path = os.path.join(raw_dir, 'hr_employee_data.xlsx')
    df.to_excel(excel_path, index=False, sheet_name='HR_Data')
    print(f"✅ Excel saved to:   {excel_path}")

    # ── Data Quality Checks ──────────────────────────────────────────────
    print(f"\n{'═' * 60}")
    print("DATA QUALITY CHECKS")
    print(f"{'═' * 60}")

    issues = []
    # Check unique IDs
    if df['Employee_ID'].nunique() != len(df):
        issues.append("❌ Duplicate Employee IDs found!")
    else:
        print("✅ All Employee IDs are unique")

    # Check salary consistency
    salary_check = (df['Annual_Salary'] == df['Monthly_Salary'] * 12).all()
    if salary_check:
        print("✅ Annual salary = Monthly salary × 12 for all records")
    else:
        issues.append("❌ Salary inconsistency found!")

    # Check attendance consistency
    att_check = (df['Days_Present'] + df['Days_Absent'] + df['Leave_Days'] == df['Working_Days']).all()
    if att_check:
        print("✅ Attendance days are consistent (Present + Absent + Leave = Working Days)")
    else:
        issues.append("❌ Attendance inconsistency found!")

    # Check attrition has exit date
    left_no_exit = df[(df['Attrition'] == 'Yes') & (df['Exit_Date'] == '')].shape[0]
    active_has_exit = df[(df['Attrition'] == 'No') & (df['Exit_Date'] != '')].shape[0]
    if left_no_exit == 0 and active_has_exit == 0:
        print("✅ Attrition and Exit_Date are consistent")
    else:
        issues.append(f"❌ {left_no_exit} left employees missing exit date, {active_has_exit} active with exit date")

    # Check attendance percentage
    att_pct_check = ((df['Attendance_Percentage'] >= 0) & (df['Attendance_Percentage'] <= 100)).all()
    if att_pct_check:
        print("✅ All attendance percentages are in [0, 100]")
    else:
        issues.append("❌ Invalid attendance percentages found!")

    # Check no nulls in key fields
    null_check = df[['Employee_ID', 'Employee_Name', 'Department', 'Monthly_Salary',
                      'Performance_Rating', 'Attrition']].isnull().any().any()
    if not null_check:
        print("✅ No null values in key fields")
    else:
        issues.append("❌ Null values in key fields!")

    if issues:
        print("\n⚠️  ISSUES FOUND:")
        for issue in issues:
            print(f"   {issue}")
    else:
        print(f"\n🎉 ALL QUALITY CHECKS PASSED!")

    print(f"\n{'═' * 60}")
    print("DATASET GENERATION COMPLETE")
    print(f"{'═' * 60}")


if __name__ == '__main__':
    main()
