"""
HR Analytics Dashboard — Data Cleaning & Feature Engineering Pipeline
=====================================================================
Loads raw HR data, performs cleaning, validation, and feature engineering.
Outputs a clean analytical dataset.

Author : HR Analytics Project
Created: 2026-08-19
Input  : data/raw/hr_employee_data.csv
Output : data/processed/hr_analytics_clean.csv
"""

import os
import sys
import pandas as pd
import numpy as np
from datetime import datetime

# ── Paths ────────────────────────────────────────────────────────────────────
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA = os.path.join(PROJECT_ROOT, 'data', 'raw', 'hr_employee_data.csv')
PROCESSED_DIR = os.path.join(PROJECT_ROOT, 'data', 'processed')
OUTPUT_PATH = os.path.join(PROCESSED_DIR, 'hr_analytics_clean.csv')


def load_data() -> pd.DataFrame:
    """Load raw HR data."""
    print("Loading raw data...")
    if not os.path.exists(RAW_DATA):
        print(f"❌ Raw data not found at: {RAW_DATA}")
        print("   Run scripts/generate_dataset.py first.")
        sys.exit(1)
    df = pd.read_csv(RAW_DATA)
    print(f"   Loaded {df.shape[0]} rows × {df.shape[1]} columns")
    return df


def check_duplicates(df: pd.DataFrame) -> pd.DataFrame:
    """Check for and report duplicate records."""
    print("\n── Duplicate Detection ──")
    dup_ids = df['Employee_ID'].duplicated().sum()
    dup_rows = df.duplicated().sum()
    print(f"   Duplicate Employee IDs : {dup_ids}")
    print(f"   Fully duplicate rows   : {dup_rows}")
    if dup_ids > 0:
        print("   ⚠️  Removing duplicate Employee IDs (keeping first)...")
        df = df.drop_duplicates(subset='Employee_ID', keep='first').reset_index(drop=True)
        print(f"   After dedup: {len(df)} rows")
    else:
        print("   ✅ No duplicates found")
    return df


def fix_data_types(df: pd.DataFrame) -> pd.DataFrame:
    """Correct data types for all columns."""
    print("\n── Data Type Corrections ──")

    # Date columns
    df['Hire_Date'] = pd.to_datetime(df['Hire_Date'], errors='coerce')
    df['Exit_Date'] = pd.to_datetime(df['Exit_Date'], errors='coerce')

    # Integer columns
    int_cols = ['Age', 'Job_Level', 'Years_at_Company', 'Total_Working_Years',
                'Monthly_Salary', 'Annual_Salary', 'Bonus',
                'Performance_Rating', 'Previous_Performance_Rating',
                'Training_Hours', 'Promotion_Last_5_Years',
                'Working_Days', 'Days_Present', 'Days_Absent',
                'Leave_Days', 'Late_Days', 'Overtime_Hours',
                'Job_Satisfaction', 'Work_Life_Balance',
                'Environment_Satisfaction', 'Relationship_Satisfaction']
    for col in int_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Float columns
    float_cols = ['Salary_Hike_Percentage', 'Attendance_Percentage']
    for col in float_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')

    # Categorical columns
    cat_cols = ['Gender', 'Marital_Status', 'Department', 'Job_Role',
                'Education', 'Employment_Status', 'Work_Mode',
                'Employment_Type', 'Salary_Band', 'Training_Completed',
                'Attrition', 'Attrition_Reason', 'Location']
    for col in cat_cols:
        if col in df.columns:
            df[col] = df[col].astype(str).str.strip()

    print("   ✅ Data types corrected")
    return df


def handle_missing_values(df: pd.DataFrame) -> pd.DataFrame:
    """Handle missing values with documented decisions."""
    print("\n── Missing Value Handling ──")
    missing = df.isnull().sum()
    missing_cols = missing[missing > 0]

    if len(missing_cols) == 0:
        print("   ✅ No missing values found")
    else:
        print(f"   Missing values found in {len(missing_cols)} columns:")
        for col, count in missing_cols.items():
            pct = count / len(df) * 100
            print(f"      {col}: {count} ({pct:.1f}%)")

        # Decision: Fill Exit_Date NaT for active employees is expected, not missing
        # Other numeric missings: fill with median
        # Other categorical missings: fill with mode
        numeric_cols = df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if df[col].isnull().sum() > 0:
                median_val = df[col].median()
                df[col] = df[col].fillna(median_val)
                print(f"      → {col}: filled {df[col].isnull().sum()} remaining with median ({median_val})")

        cat_cols_with_na = df.select_dtypes(include=['object']).columns
        for col in cat_cols_with_na:
            if col not in ['Exit_Date', 'Attrition_Reason'] and df[col].isnull().sum() > 0:
                mode_val = df[col].mode()[0]
                df[col] = df[col].fillna(mode_val)
                print(f"      → {col}: filled with mode ({mode_val})")

    return df


def validate_data(df: pd.DataFrame) -> pd.DataFrame:
    """Validate data integrity and fix inconsistencies."""
    print("\n── Data Validation ──")
    issues_fixed = 0

    # 1. Salary consistency: Annual = Monthly × 12
    salary_mismatch = df['Annual_Salary'] != df['Monthly_Salary'] * 12
    if salary_mismatch.any():
        n = salary_mismatch.sum()
        df.loc[salary_mismatch, 'Annual_Salary'] = df.loc[salary_mismatch, 'Monthly_Salary'] * 12
        print(f"   🔧 Fixed {n} salary inconsistencies (Annual = Monthly × 12)")
        issues_fixed += n
    else:
        print("   ✅ Salary consistency: OK")

    # 2. Attendance consistency: Present + Absent + Leave = Working Days
    att_sum = df['Days_Present'] + df['Days_Absent'] + df['Leave_Days']
    att_mismatch = att_sum != df['Working_Days']
    if att_mismatch.any():
        n = att_mismatch.sum()
        # Adjust Days_Absent to make it consistent
        df.loc[att_mismatch, 'Days_Absent'] = (
            df.loc[att_mismatch, 'Working_Days'] -
            df.loc[att_mismatch, 'Days_Present'] -
            df.loc[att_mismatch, 'Leave_Days']
        )
        # If Days_Absent goes negative, reduce Leave_Days
        neg_absent = df['Days_Absent'] < 0
        if neg_absent.any():
            df.loc[neg_absent, 'Leave_Days'] = df.loc[neg_absent, 'Leave_Days'] + df.loc[neg_absent, 'Days_Absent']
            df.loc[neg_absent, 'Days_Absent'] = 0
            df.loc[neg_absent, 'Leave_Days'] = df.loc[neg_absent, 'Leave_Days'].clip(lower=0)
            # Recalculate Days_Present if needed
            df.loc[neg_absent, 'Days_Present'] = (
                df.loc[neg_absent, 'Working_Days'] -
                df.loc[neg_absent, 'Leave_Days'] -
                df.loc[neg_absent, 'Days_Absent']
            )
        print(f"   🔧 Fixed {n} attendance inconsistencies")
        issues_fixed += n
    else:
        print("   ✅ Attendance consistency: OK")

    # 3. Recalculate Attendance Percentage
    df['Attendance_Percentage'] = round((df['Days_Present'] / df['Working_Days']) * 100, 1)
    print("   ✅ Attendance percentage recalculated")

    # 4. Attrition vs Exit Date consistency
    left_no_exit = (df['Attrition'] == 'Yes') & (df['Exit_Date'].isna())
    active_has_exit = (df['Attrition'] == 'No') & (df['Exit_Date'].notna())
    if left_no_exit.any():
        n = left_no_exit.sum()
        print(f"   ⚠️  {n} employees marked 'Left' but no Exit_Date — assigning 2026-01-01")
        df.loc[left_no_exit, 'Exit_Date'] = pd.Timestamp('2026-01-01')
        issues_fixed += n
    if active_has_exit.any():
        n = active_has_exit.sum()
        print(f"   ⚠️  {n} active employees have Exit_Date — clearing")
        df.loc[active_has_exit, 'Exit_Date'] = pd.NaT
        issues_fixed += n
    if not left_no_exit.any() and not active_has_exit.any():
        print("   ✅ Attrition / Exit_Date consistency: OK")

    # 5. Rating ranges
    for col in ['Performance_Rating', 'Previous_Performance_Rating',
                'Job_Satisfaction', 'Work_Life_Balance',
                'Environment_Satisfaction', 'Relationship_Satisfaction']:
        out_of_range = (df[col] < 1) | (df[col] > 5)
        if out_of_range.any():
            n = out_of_range.sum()
            df[col] = df[col].clip(1, 5)
            print(f"   🔧 Clipped {n} out-of-range values in {col}")
            issues_fixed += n

    # 6. Salary positivity
    neg_salary = df['Monthly_Salary'] <= 0
    if neg_salary.any():
        n = neg_salary.sum()
        print(f"   ⚠️  {n} non-positive salaries found!")
        issues_fixed += n

    # 7. Age range
    age_invalid = (df['Age'] < 18) | (df['Age'] > 70)
    if age_invalid.any():
        n = age_invalid.sum()
        df['Age'] = df['Age'].clip(18, 70)
        print(f"   🔧 Clipped {n} ages to [18, 70]")
        issues_fixed += n

    if issues_fixed == 0:
        print("   ✅ All validation checks passed — no fixes needed")
    else:
        print(f"   📋 Total issues fixed: {issues_fixed}")

    return df


def detect_outliers(df: pd.DataFrame) -> None:
    """Identify and report outliers using IQR method (report only, don't remove)."""
    print("\n── Outlier Detection (IQR Method) ──")
    numeric_cols = ['Monthly_Salary', 'Age', 'Years_at_Company', 'Total_Working_Years',
                    'Overtime_Hours', 'Training_Hours', 'Days_Absent', 'Leave_Days']

    for col in numeric_cols:
        Q1 = df[col].quantile(0.25)
        Q3 = df[col].quantile(0.75)
        IQR = Q3 - Q1
        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR
        outliers = df[(df[col] < lower) | (df[col] > upper)]
        if len(outliers) > 0:
            print(f"   {col}: {len(outliers)} outliers (range: {lower:.0f} – {upper:.0f})")
        else:
            print(f"   {col}: No outliers")

    print("   ℹ️  Outliers reported but NOT removed (business-valid extreme values)")


def feature_engineering(df: pd.DataFrame) -> pd.DataFrame:
    """Create derived features for analysis."""
    print("\n── Feature Engineering ──")

    # 1. Age Group
    df['Age_Group'] = pd.cut(df['Age'],
                              bins=[17, 25, 35, 45, 55, 70],
                              labels=['18-25', '26-35', '36-45', '46-55', '56+'])
    print("   ✅ Age_Group created")

    # 2. Tenure Group
    df['Tenure_Group'] = pd.cut(df['Years_at_Company'],
                                 bins=[-1, 1, 3, 5, 10, 30],
                                 labels=['0-1 yr', '2-3 yrs', '4-5 yrs', '6-10 yrs', '10+ yrs'])
    print("   ✅ Tenure_Group created")

    # 3. Experience Level
    df['Experience_Level'] = pd.cut(df['Total_Working_Years'],
                                     bins=[-1, 2, 5, 10, 20, 45],
                                     labels=['Entry', 'Junior', 'Mid', 'Senior', 'Expert'])
    print("   ✅ Experience_Level created")

    # 4. Overtime Category
    df['Overtime_Category'] = pd.cut(df['Overtime_Hours'],
                                      bins=[-1, 10, 25, 40, 100],
                                      labels=['Low', 'Moderate', 'High', 'Very High'])
    print("   ✅ Overtime_Category created")

    # 5. Salary per Year of Experience
    df['Salary_Per_Experience_Year'] = np.where(
        df['Total_Working_Years'] > 0,
        round(df['Monthly_Salary'] / df['Total_Working_Years'], 0),
        df['Monthly_Salary']
    )
    print("   ✅ Salary_Per_Experience_Year created")

    # 6. Satisfaction Index (average of all satisfaction scores)
    df['Satisfaction_Index'] = round(
        (df['Job_Satisfaction'] + df['Work_Life_Balance'] +
         df['Environment_Satisfaction'] + df['Relationship_Satisfaction']) / 4, 2
    )
    print("   ✅ Satisfaction_Index created (avg of 4 satisfaction metrics)")

    # 7. Performance Change
    df['Performance_Change'] = df['Performance_Rating'] - df['Previous_Performance_Rating']
    print("   ✅ Performance_Change created")

    # 8. High Performer Flag
    df['Is_High_Performer'] = np.where(df['Performance_Rating'] >= 4, 'Yes', 'No')
    print("   ✅ Is_High_Performer flag created")

    # 9. Flight Risk Score (composite risk indicator)
    risk_score = 0
    risk_score = np.where(df['Job_Satisfaction'] <= 2, 2, 0)
    risk_score = risk_score + np.where(df['Work_Life_Balance'] <= 2, 1.5, 0)
    risk_score = risk_score + np.where(df['Salary_Band'].isin(['Low', 'Lower-Mid']), 1.5, 0)
    risk_score = risk_score + np.where(df['Overtime_Hours'] > 40, 1.5, 0)
    risk_score = risk_score + np.where(df['Years_at_Company'] < 2, 1, 0)
    risk_score = risk_score + np.where(
        (df['Performance_Rating'] >= 4) & (df['Promotion_Last_5_Years'] == 0) & (df['Years_at_Company'] > 3),
        1.5, 0
    )
    df['Flight_Risk_Score'] = np.round(risk_score, 1)
    df['Flight_Risk_Level'] = pd.cut(df['Flight_Risk_Score'],
                                      bins=[-0.1, 2, 4, 10],
                                      labels=['Low', 'Medium', 'High'])
    print("   ✅ Flight_Risk_Score and Flight_Risk_Level created")

    # 10. Hire Year and Hire Month
    df['Hire_Year'] = df['Hire_Date'].dt.year
    df['Hire_Month'] = df['Hire_Date'].dt.month
    print("   ✅ Hire_Year and Hire_Month extracted")

    # 11. Exit Year (for attrition employees)
    df['Exit_Year'] = df['Exit_Date'].dt.year
    print("   ✅ Exit_Year extracted")

    # 12. Job Level Label
    level_map = {1: 'Entry', 2: 'Junior', 3: 'Mid-Level', 4: 'Senior', 5: 'Director'}
    df['Job_Level_Label'] = df['Job_Level'].map(level_map)
    print("   ✅ Job_Level_Label created")

    print(f"\n   Total features after engineering: {df.shape[1]} columns")
    return df


def save_processed_data(df: pd.DataFrame) -> None:
    """Save the cleaned and engineered dataset."""
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"\n✅ Processed data saved to: {OUTPUT_PATH}")
    print(f"   Shape: {df.shape[0]} rows × {df.shape[1]} columns")

    # Also save Excel
    excel_path = os.path.join(PROCESSED_DIR, 'hr_analytics_clean.xlsx')
    df.to_excel(excel_path, index=False, sheet_name='HR_Analytics')
    print(f"✅ Excel saved to: {excel_path}")


def print_summary(df: pd.DataFrame) -> None:
    """Print final dataset summary."""
    print(f"\n{'═' * 60}")
    print("PROCESSED DATASET SUMMARY")
    print(f"{'═' * 60}")
    print(f"Total Records       : {len(df)}")
    print(f"Total Features      : {df.shape[1]}")
    print(f"Active Employees    : {(df['Employment_Status'] == 'Active').sum()}")
    print(f"Employees Left      : {(df['Attrition'] == 'Yes').sum()}")
    print(f"Attrition Rate      : {(df['Attrition'] == 'Yes').mean() * 100:.1f}%")
    print(f"Avg Monthly Salary  : ${df['Monthly_Salary'].mean():,.0f}")
    print(f"Avg Attendance %    : {df['Attendance_Percentage'].mean():.1f}%")
    print(f"Avg Satisfaction    : {df['Satisfaction_Index'].mean():.2f}")
    print(f"High Flight Risk    : {(df['Flight_Risk_Level'] == 'High').sum()} employees")
    print(f"\nMissing Values      :")
    missing = df.isnull().sum()
    missing_total = missing[missing > 0]
    if len(missing_total) == 0:
        print(f"   None (except expected NaT in Exit_Date for active employees)")
    else:
        for col, cnt in missing_total.items():
            print(f"   {col}: {cnt}")
    print(f"{'═' * 60}")


def main():
    """Run the complete data pipeline."""
    print("=" * 60)
    print("HR ANALYTICS — DATA CLEANING & ENGINEERING PIPELINE")
    print("=" * 60)

    df = load_data()
    df = check_duplicates(df)
    df = fix_data_types(df)
    df = handle_missing_values(df)
    df = validate_data(df)
    detect_outliers(df)
    df = feature_engineering(df)
    save_processed_data(df)
    print_summary(df)

    print("\n🎉 DATA PIPELINE COMPLETE\n")


if __name__ == '__main__':
    main()
