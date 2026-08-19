"""
HR Analytics Dashboard — Power BI Project (PBIP) Generator
============================================================
Generates a complete, functional Power BI Project (.pbip) folder structure
including report configuration, semantic model, table definitions, and
predefined DAX measures.

Author : HR Analytics Project
Created: 2026-08-19
"""

import os
import json
import pandas as pd

# ── Paths ────────────────────────────────────────────────────────────────────
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV_PATH = os.path.join(PROJECT_ROOT, 'data', 'processed', 'hr_analytics_clean.csv')
PBIP_DIR = os.path.join(PROJECT_ROOT, 'dashboard', 'PowerBI_Project')
REPORT_DIR = os.path.join(PBIP_DIR, 'HR_Analytics_Dashboard.Report')
MODEL_DIR = os.path.join(PBIP_DIR, 'HR_Analytics_Dashboard.SemanticModel')


def get_data_type(series):
    """Map pandas data type to Power BI Tabular Model data type."""
    col_name = series.name
    if col_name in ['Hire_Date', 'Exit_Date']:
        return 'dateTime'
    if pd.api.types.is_integer_dtype(series):
        return 'int64'
    if pd.api.types.is_float_dtype(series):
        return 'double'
    if pd.api.types.is_bool_dtype(series):
        return 'boolean'
    return 'string'


def build_model_json(df):
    """Build the model.bim structure containing tables, columns, and measures."""
    # Define columns
    columns = []
    for col in df.columns:
        dt = get_data_type(df[col])
        col_def = {
            "name": col,
            "dataType": dt,
            "sourceColumn": col
        }
        if dt == 'dateTime':
            col_def["formatString"] = "yyyy-MM-dd"
        elif dt == 'int64':
            col_def["formatString"] = "#,0"
        elif dt == 'double':
            col_def["formatString"] = "0.00" if 'Percentage' in col or 'Pct' in col or 'Index' in col or 'Score' in col else "#,0.0"
        columns.append(col_def)

    # Define measures from DAX_Measures.md
    measures = [
        {"name": "Total Employees", "expression": "COUNTROWS('Fact_Employee')", "formatString": "#,0"},
        {"name": "Active Employees", "expression": "CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Attrition] = \"No\")", "formatString": "#,0"},
        {"name": "Employees Exited", "expression": "CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Attrition] = \"Yes\")", "formatString": "#,0"},
        {"name": "New Hires", "expression": "CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Hire_Year] = YEAR(TODAY()))", "formatString": "#,0"},
        {"name": "Average Tenure", "expression": "AVERAGE('Fact_Employee'[Years_at_Company])", "formatString": "0.0"},
        {"name": "Average Age", "expression": "AVERAGE('Fact_Employee'[Age])", "formatString": "0.0"},
        {"name": "Attrition Rate", "expression": "DIVIDE(CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Attrition] = \"Yes\"), COUNTROWS('Fact_Employee'), 0)", "formatString": "0.0%"},
        {"name": "Attrition Count", "expression": "CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Attrition] = \"Yes\")", "formatString": "#,0"},
        {"name": "Voluntary Attrition", "expression": "CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Attrition] = \"Yes\", NOT('Fact_Employee'[Attrition_Reason] IN {\"Laid Off\"}))", "formatString": "#,0"},
        {"name": "Involuntary Attrition", "expression": "CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Attrition] = \"Yes\", 'Fact_Employee'[Attrition_Reason] = \"Laid Off\")", "formatString": "#,0"},
        {"name": "Average Monthly Salary", "expression": "AVERAGE('Fact_Employee'[Monthly_Salary])", "formatString": "$#,0"},
        {"name": "Median Monthly Salary", "expression": "MEDIAN('Fact_Employee'[Monthly_Salary])", "formatString": "$#,0"},
        {"name": "Average Annual Salary", "expression": "AVERAGE('Fact_Employee'[Annual_Salary])", "formatString": "$#,0"},
        {"name": "Salary Range", "expression": "MAX('Fact_Employee'[Monthly_Salary]) - MIN('Fact_Employee'[Monthly_Salary])", "formatString": "$#,0"},
        {"name": "Average Salary Hike", "expression": "AVERAGE('Fact_Employee'[Salary_Hike_Percentage])", "formatString": "0.0%"},
        {"name": "Average Bonus", "expression": "AVERAGE('Fact_Employee'[Bonus])", "formatString": "$#,0"},
        {"name": "Average Attendance %", "expression": "AVERAGE('Fact_Employee'[Attendance_Percentage])", "formatString": "0.0%"},
        {"name": "Average Absence Days", "expression": "AVERAGE('Fact_Employee'[Days_Absent])", "formatString": "0.0"},
        {"name": "Average Leave Days", "expression": "AVERAGE('Fact_Employee'[Leave_Days])", "formatString": "0.0"},
        {"name": "Average Late Days", "expression": "AVERAGE('Fact_Employee'[Late_Days])", "formatString": "0.0"},
        {"name": "Average Overtime Hours", "expression": "AVERAGE('Fact_Employee'[Overtime_Hours])", "formatString": "0.0"},
        {"name": "High Overtime Count", "expression": "CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Overtime_Hours] > 40)", "formatString": "#,0"},
        {"name": "Average Performance Rating", "expression": "AVERAGE('Fact_Employee'[Performance_Rating])", "formatString": "0.00"},
        {"name": "High Performers %", "expression": "DIVIDE(CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Performance_Rating] >= 4), COUNTROWS('Fact_Employee'), 0)", "formatString": "0.0%"},
        {"name": "Low Performers %", "expression": "DIVIDE(CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Performance_Rating] <= 2), COUNTROWS('Fact_Employee'), 0)", "formatString": "0.0%"},
        {"name": "Training Completion Rate", "expression": "DIVIDE(CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Training_Completed] = \"Yes\"), COUNTROWS('Fact_Employee'), 0)", "formatString": "0.0%"},
        {"name": "Average Training Hours", "expression": "AVERAGE('Fact_Employee'[Training_Hours])", "formatString": "0.0"},
        {"name": "Promotion Rate", "expression": "DIVIDE(CALCULATE(COUNTROWS('Fact_Employee'), 'Fact_Employee'[Promotion_Last_5_Years] = 1), COUNTROWS('Fact_Employee'), 0)", "formatString": "0.0%"},
        {"name": "Average Job Satisfaction", "expression": "AVERAGE('Fact_Employee'[Job_Satisfaction])", "formatString": "0.00"},
        {"name": "Average Work-Life Balance", "expression": "AVERAGE('Fact_Employee'[Work_Life_Balance])", "formatString": "0.00"},
        {"name": "Average Environment Satisfaction", "expression": "AVERAGE('Fact_Employee'[Environment_Satisfaction])", "formatString": "0.00"},
        {"name": "Average Relationship Satisfaction", "expression": "AVERAGE('Fact_Employee'[Relationship_Satisfaction])", "formatString": "0.00"},
        {"name": "Average Overall Satisfaction", "expression": "AVERAGE('Fact_Employee'[Satisfaction_Index])", "formatString": "0.00"}
    ]

    # Partition query expression referencing local clean CSV
    local_csv_escaped = CSV_PATH.replace("\\", "\\\\")
    m_expression = [
        "let",
        f'    Source = Csv.Document(File.Contents("{local_csv_escaped}"),[Delimiter=",", Columns={len(df.columns)}, Encoding=65001, QuoteStyle=QuoteStyle.None]),',
        '    #"Promoted Headers" = Table.PromoteHeaders(Source, [PromoteAllScalars=true])',
        "in",
        '    #"Promoted Headers"'
    ]

    # Construct the JSON model
    model = {
        "name": "HR_Analytics_Model",
        "compatibilityLevel": 1560,
        "model": {
            "culture": "en-US",
            "defaultPowerBIDataSourceVersion": "powerBI_V3",
            "sourceQueryCulture": "en-US",
            "tables": [
                {
                    "name": "Fact_Employee",
                    "columns": columns,
                    "measures": measures,
                    "partitions": [
                        {
                            "name": "Fact_Employee-Partition",
                            "mode": "import",
                            "source": {
                                "type": "m",
                                "expression": m_expression
                            }
                        }
                    ]
                }
            ]
        }
    }
    return model


def main():
    print("=" * 60)
    print("HR ANALYTICS — POWER BI PROJECT (PBIP) GENERATOR")
    print("=" * 60)

    # Ensure directories exist
    os.makedirs(REPORT_DIR, exist_ok=True)
    os.makedirs(MODEL_DIR, exist_ok=True)

    # Load dataframe to get metadata
    if not os.path.exists(CSV_PATH):
        print(f"❌ Clean CSV not found at: {CSV_PATH}")
        print("   Please run scripts/data_pipeline.py first.")
        return
    df = pd.read_csv(CSV_PATH)

    # 1. Create HR_Analytics_Dashboard.pbip
    pbip_path = os.path.join(PBIP_DIR, 'HR_Analytics_Dashboard.pbip')
    pbip_content = {
        "version": "1.0",
        "settings": {
            "report": {
                "path": "HR_Analytics_Dashboard.Report"
            },
            "semanticModel": {
                "path": "HR_Analytics_Dashboard.SemanticModel"
            }
        }
    }
    with open(pbip_path, 'w', encoding='utf-8') as f:
        json.dump(pbip_content, f, indent=2)
    print(f"✅ Created: {os.path.basename(pbip_path)}")

    # 2. Create HR_Analytics_Dashboard.Report/definition.pbir
    pbir_path = os.path.join(REPORT_DIR, 'definition.pbir')
    pbir_content = {
        "version": "1.0",
        "datasetReference": {
            "byPath": {
                "path": "../HR_Analytics_Dashboard.SemanticModel"
            },
            "byConnection": None
        }
    }
    with open(pbir_path, 'w', encoding='utf-8') as f:
        json.dump(pbir_content, f, indent=2)
    print(f"✅ Created: definition.pbir")

    # 3. Create HR_Analytics_Dashboard.SemanticModel/definition.pbism
    pbism_path = os.path.join(MODEL_DIR, 'definition.pbism')
    pbism_content = {
        "version": "1.0",
        "settings": {}
    }
    with open(pbism_path, 'w', encoding='utf-8') as f:
        json.dump(pbism_content, f, indent=2)
    print(f"✅ Created: definition.pbism")

    # 4. Create HR_Analytics_Dashboard.SemanticModel/model.bim
    model_bim_path = os.path.join(MODEL_DIR, 'model.bim')
    model_bim_content = build_model_json(df)
    with open(model_bim_path, 'w', encoding='utf-8') as f:
        json.dump(model_bim_content, f, indent=2)
    print(f"✅ Created: model.bim (with {len(df.columns)} columns and 33 DAX measures)")

    print("\n🎉 POWER BI PROJECT GENERATION COMPLETE")
    print("=" * 60)


if __name__ == '__main__':
    main()
