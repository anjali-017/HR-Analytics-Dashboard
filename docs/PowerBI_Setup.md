# Power BI Setup Guide — HR Analytics Dashboard

This guide explains how to set up the HR Analytics Dashboard in Power BI Desktop.

---

## Prerequisites

1. **Power BI Desktop** (latest version) — [Download](https://powerbi.microsoft.com/desktop/)
2. **Processed Dataset**: `data/processed/hr_analytics_clean.csv` or `hr_analytics_clean.xlsx`

---

## Step 1: Import Data

1. Open Power BI Desktop
2. Click **Get Data** → **Text/CSV** (or **Excel**)
3. Navigate to `data/processed/hr_analytics_clean.csv`
4. Click **Load**
5. Verify that all 55 columns are loaded with correct data types

### Data Type Corrections
If needed, go to **Transform Data** and set:
| Column | Expected Type |
|--------|---------------|
| Hire_Date, Exit_Date | Date |
| Monthly_Salary, Annual_Salary, Bonus | Decimal Number |
| Age, Job_Level, Performance_Rating | Whole Number |
| Attendance_Percentage, Salary_Hike_Percentage | Decimal Number |
| All satisfaction ratings | Whole Number |

---

## Step 2: Create Data Model (Optional Star Schema)

For an optimized model, split the flat table into fact/dimension tables:

### Option A: Use the Flat Table (Simpler)
- Use `hr_analytics_clean` directly as a single table
- This works well for smaller datasets like this one

### Option B: Create Star Schema (Professional)
1. Import the flat CSV
2. Use **Transform Data** to create separate tables:
   - **Dim_Department**: Select distinct `Department` values
   - **Dim_Location**: Select distinct `Location` values
3. Create relationships as described in `docs/Data_Model.md`

---

## Step 3: Add DAX Measures

1. In the **Model** view, create a new table called `_Measures`
2. Add all measures from `dashboard/DAX_Measures.md`
3. Key measures to create first:

```dax
Total Employees = COUNTROWS('hr_analytics_clean')

Attrition Rate = 
    DIVIDE(
        CALCULATE(COUNTROWS('hr_analytics_clean'), 'hr_analytics_clean'[Attrition] = "Yes"),
        COUNTROWS('hr_analytics_clean'),
        0
    )

Average Monthly Salary = AVERAGE('hr_analytics_clean'[Monthly_Salary])

Average Attendance = AVERAGE('hr_analytics_clean'[Attendance_Percentage])

Average Performance = AVERAGE('hr_analytics_clean'[Performance_Rating])
```

---

## Step 4: Create Dashboard Pages

### Page 1: Executive Overview
1. Add **KPI Cards** for: Total Employees, Attrition Rate, Avg Salary, Avg Attendance, Avg Performance
2. Add **Bar Chart**: Employee Count by Department
3. Add **Column Chart**: Attrition Rate by Department
4. Add **Donut Chart**: Gender Distribution
5. Add **Bar Chart**: Salary by Department

### Page 2: Attrition Analysis
1. Add **KPI Cards**: Attrition Rate, Total Exits, Voluntary Exits
2. Add charts: Attrition by Department, Age Group, Salary Band, Overtime, Satisfaction
3. Add **Donut Chart**: Attrition Reasons
4. Add **Matrix**: Department × Salary Band attrition

### Page 3: Attendance Analysis
1. Add KPI Cards: Avg Attendance %, Avg Absent Days, Avg Overtime
2. Add charts: Attendance by Department, Overtime by Department
3. Add **Grouped Bar**: Active vs Left comparison

### Page 4: Salary & Compensation
1. Add KPI Cards: Avg Salary, Median Salary, Salary Range, Avg Hike
2. Add charts: Salary by Department, Job Level, Experience
3. Add **Stacked Bar**: Salary Band vs Attrition

### Page 5: Performance & Satisfaction
1. Add KPI Cards: Avg Performance, High Performers %, Training Completion Rate
2. Add charts: Performance Distribution, Performance by Department
3. Add **Radar Chart**: Satisfaction metrics (Active vs Left)

### Page 6: Workforce Insights
1. Add KPI Cards: Total Employees, Avg Age, Avg Tenure
2. Add charts: Age, Education, Work Mode, Employment Type distributions
3. Add **Bar Chart**: Tenure Distribution

---

## Step 5: Add Slicers (Filters)

Add the following slicers to each page:
- Department
- Gender
- Job Level (or Job_Level_Label)
- Work Mode
- Location
- Employment Type
- Age Group

Configure slicers:
1. Set **Sync slicers** across pages for consistent filtering
2. Use **Dropdown** style for compact layout
3. Enable **Clear** button on each slicer

---

## Step 6: Apply Formatting

### Color Palette
| Use | Color |
|-----|-------|
| Primary | #3B82F6 |
| Secondary | #8B5CF6 |
| Success/Positive | #10B981 |
| Warning | #F59E0B |
| Danger/Negative | #EF4444 |
| Background | #0F172A (dark) or #FFFFFF (light) |

### Formatting Tips
- Use **Inter** or **Segoe UI** font family
- Set consistent number formats: `$#,##0` for salary, `0.0%` for percentages
- Add conditional formatting to highlight high attrition rates (red > 30%)
- Use **Alt Text** on all visuals for accessibility

---

## Step 7: Add Interactivity

1. **Cross-filtering**: Ensure clicking one visual filters others on the same page
2. **Drill-through**: Enable drill-through from Department overview to detailed department page
3. **Tooltips**: Add custom tooltips showing employee count, attrition rate, avg salary on hover
4. **Bookmarks**: Create bookmarks for common filter combinations

---

## Step 8: Publish (Optional)

1. Click **Publish** → Select your workspace
2. Configure **Scheduled Refresh** if connected to a live data source
3. Share the dashboard link with stakeholders

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Missing columns | Re-run `scripts/data_pipeline.py` to regenerate processed data |
| Wrong data types | Check Transform Data and manually set types |
| Measures not working | Verify column names match exactly (case-sensitive) |
| Blank visuals | Check slicer selections, try Reset Filters |

---

## File Reference

| File | Purpose |
|------|---------|
| `data/processed/hr_analytics_clean.csv` | Primary data source |
| `data/processed/hr_analytics_clean.xlsx` | Alternative data source |
| `dashboard/DAX_Measures.md` | All DAX measure definitions |
| `docs/Data_Model.md` | Star schema documentation |
| `docs/Data_Dictionary.md` | Column descriptions |
