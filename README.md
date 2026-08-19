# HR Analytics Dashboard

> A comprehensive, end-to-end HR Analytics project demonstrating data engineering, SQL development, Python analysis, interactive dashboard design, and business intelligence — built as a recruiter-ready portfolio project.

![Dashboard](dashboard/index.html)

---

## 📋 Project Overview

This project builds a complete **HR Analytics Dashboard** that enables HR teams to analyze workforce metrics, identify attrition patterns, and make data-driven decisions. It covers the full analytics lifecycle from data generation to interactive visualization.

### Business Problem

Employee attrition costs organizations 50-200% of an employee's annual salary in replacement costs. This project provides HR leadership with:
- **Real-time workforce visibility** across departments, roles, and demographics
- **Attrition risk identification** through multi-factor analysis
- **Compensation benchmarking** across departments and job levels
- **Performance and satisfaction tracking** with retention correlation
- **Proactive flight risk scoring** to enable targeted retention interventions

---

## 🎯 Objectives

1. Generate and clean a realistic HR dataset (1,200 employees, 55 features)
2. Develop professional SQL analytical queries (9 script files)
3. Perform comprehensive Python statistical analysis (25+ charts)
4. Build an interactive 6-page web dashboard with filters
5. Create Power BI-ready data model, DAX measures, and setup guide
6. Generate a professional PDF analytics report
7. Deliver actionable HR business insights with recommendations

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| **Interactive Dashboard** | 6-page web dashboard with dark theme, Chart.js charts, and live filters |
| **SQL Analytics** | 9 SQL scripts with CTEs, window functions, JOINs, and business queries |
| **Python Analysis** | 25+ professional charts covering attrition, salary, attendance, performance |
| **Flight Risk Model** | Composite scoring system that effectively predicts employee attrition |
| **KPI Framework** | 30+ HR KPIs across workforce, attrition, salary, attendance, performance |
| **PDF Report** | Professional consulting-style report with insights and recommendations |
| **Star Schema** | Proper data model with fact and dimension tables |
| **Power BI Ready** | DAX measures, data model docs, and step-by-step setup guide |

---

## 📊 Dataset

| Attribute | Value |
|-----------|-------|
| Records | 1,200 employees |
| Features | 55 columns (41 original + 14 engineered) |
| Type | Synthetic (realistic relationships) |
| Departments | 9 |
| Job Roles | 37 |
| Locations | 8 |
| Attrition Rate | ~36% |

The dataset includes realistic relationships between fields:
- Salary correlates with experience, education, and job level
- Attrition is influenced by satisfaction, overtime, salary, and tenure
- Attendance percentages are mathematically consistent
- Performance ratings correlate with experience and promotions

See [Data Dictionary](docs/Data_Dictionary.md) for complete column descriptions.

---

## 🛠 Technology Stack

| Technology | Purpose |
|-----------|---------|
| **Python 3.14** | Data generation, cleaning, analysis, report generation |
| **pandas** | Data manipulation and analysis |
| **NumPy** | Numerical computations |
| **Matplotlib** | Static chart generation |
| **Seaborn** | Statistical visualizations |
| **SciPy** | Statistical analysis |
| **ReportLab** | PDF report generation |
| **SQL** | Database queries and analytics |
| **HTML/CSS/JavaScript** | Interactive web dashboard |
| **Chart.js** | Dashboard chart rendering |
| **Git** | Version control |

---

## 🏗 Project Architecture

```
HR-Analytics-Dashboard/
│
├── data/
│   ├── raw/                          # Original generated dataset
│   │   ├── hr_employee_data.csv
│   │   └── hr_employee_data.xlsx
│   └── processed/                    # Cleaned & engineered dataset
│       ├── hr_analytics_clean.csv
│       └── hr_analytics_clean.xlsx
│
├── scripts/
│   ├── generate_dataset.py           # Synthetic data generator
│   ├── data_pipeline.py              # Cleaning & feature engineering
│   └── generate_report.py            # PDF report generator
│
├── sql/
│   ├── 01_create_tables.sql          # Star-schema DDL
│   ├── 02_insert_or_load_data.sql    # Data loading
│   ├── 03_data_cleaning.sql          # Data quality queries
│   ├── 04_hr_kpis.sql                # Core HR KPIs
│   ├── 05_attrition_analysis.sql     # Attrition deep-dive
│   ├── 06_attendance_analysis.sql    # Attendance patterns
│   ├── 07_salary_analysis.sql        # Compensation analysis
│   ├── 08_performance_analysis.sql   # Performance metrics
│   └── 09_department_analysis.sql    # Department benchmarking
│
├── analysis/
│   └── hr_analysis.py                # Comprehensive Python analysis
│
├── dashboard/
│   ├── index.html                    # Interactive 6-page dashboard
│   ├── DAX_Measures.md               # Power BI DAX formulas
│   └── PowerBI_Project/              # Power BI project files
│
├── reports/
│   ├── charts/                       # 25+ generated charts (PNG)
│   └── HR_Analytics_Report.pdf       # Professional PDF report
│
├── docs/
│   ├── Data_Dictionary.md            # All 55 columns documented
│   ├── Data_Model.md                 # Star-schema documentation
│   └── PowerBI_Setup.md              # Power BI setup guide
│
├── screenshots/                      # Dashboard screenshots
│
├── requirements.txt                  # Python dependencies
├── README.md                         # This file
├── .gitignore                        # Git ignore rules
└── PROJECT_COMPLETION.md             # Project completion summary
```

---

## 📈 Data Pipeline

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│   Generate   │────>│    Clean &   │────>│   Analyze &  │
│   Dataset    │     │   Engineer   │     │  Visualize   │
└──────────────┘     └──────────────┘     └──────────────┘
  1,200 rows           55 features         25+ charts
  41 columns           14 derived          PDF report
  Quality checks       Validation          Business insights
```

---

## 🗄 SQL Analysis

The SQL scripts demonstrate professional SQL skills including:

| Technique | Scripts |
|-----------|---------|
| **SELECT, WHERE, ORDER BY** | All scripts |
| **GROUP BY, HAVING** | KPIs, attrition, salary, attendance |
| **CASE statements** | Risk categorization, conditional aggregation |
| **JOINs** | Cross-table analysis (employee + attendance + performance) |
| **CTEs** | Complex multi-step queries |
| **Window Functions** | RANK, PERCENT_RANK, NTILE, Running totals |
| **Subqueries** | Benchmarking, threshold calculations |
| **Aggregations** | COUNT, AVG, SUM, MIN, MAX, MEDIAN |

---

## 📊 Dashboard Pages

### Page 1 — Executive Overview
KPI cards, department distribution, attrition rates, gender breakdown, salary overview

### Page 2 — Attrition Analysis
Attrition by department, age group, salary band, overtime, satisfaction, tenure, exit reasons

### Page 3 — Attendance Analysis
Attendance by department, overtime distribution, active vs left comparison

### Page 4 — Salary & Compensation
Salary by department/level, salary band distribution, salary vs attrition, hike analysis

### Page 5 — Performance & Satisfaction
Performance distribution, satisfaction radar chart (active vs left), performance vs attrition

### Page 6 — Workforce Insights
Age, education, work mode, employment type, and tenure distributions

**Interactive Filters**: Department, Gender, Job Level, Work Mode, Location

---

## 📐 KPI Definitions

### Workforce KPIs
| KPI | Formula |
|-----|---------|
| Total Employees | COUNT(Employee_ID) |
| Active Employees | COUNT where Attrition = 'No' |
| Attrition Rate | Employees Exited / Total Employees × 100 |
| Average Tenure | AVG(Years_at_Company) |

### Salary KPIs
| KPI | Formula |
|-----|---------|
| Average Salary | AVG(Monthly_Salary) |
| Median Salary | MEDIAN(Monthly_Salary) |
| Average Hike | AVG(Salary_Hike_Percentage) |

### Performance KPIs
| KPI | Formula |
|-----|---------|
| Average Performance | AVG(Performance_Rating) |
| High Performers % | COUNT(Rating >= 4) / Total × 100 |
| Training Completion | COUNT(Completed = Yes) / Total × 100 |

### Satisfaction KPIs
| KPI | Formula |
|-----|---------|
| Satisfaction Index | AVG(Job, WLB, Environment, Relationship) / 4 |
| Flight Risk (High) | COUNT where Flight_Risk_Level = 'High' |

---

## 💡 Key Insights

1. **Customer Support** has the highest attrition rate (~44%), requiring immediate HR intervention
2. **Low salary band** employees show ~46% attrition vs ~32% for high-band employees
3. **High overtime** (>40h) is associated with ~41% attrition, suggesting workload management issues
4. **Low job satisfaction** (1-2) shows ~41% attrition vs ~22% for highly satisfied employees
5. **High performers** show ~40% attrition — a significant talent retention concern
6. The **flight risk model** effectively separates at-risk employees (~50% attrition for high-risk vs ~24% for low-risk)

---

## 📋 Business Recommendations

1. **Compensation Review** — Benchmark and adjust salaries for low-band employees
2. **Workload Management** — Cap overtime, hire additional staff in overworked departments
3. **Satisfaction Programs** — Launch regular surveys, develop targeted interventions
4. **High Performer Retention** — Fast-track promotions, mentorship, retention bonuses
5. **Department Focus** — Prioritize Customer Support for root cause analysis
6. **Flight Risk Monitoring** — Use the risk model for proactive manager check-ins
7. **Training Investment** — Align L&D programs with career growth expectations

---

## 🚀 How to Run

### Prerequisites
- Python 3.8+
- Git

### Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/HR-Analytics-Dashboard.git
cd HR-Analytics-Dashboard

# Install dependencies
pip install -r requirements.txt
```

### Generate & Analyze

```bash
# Step 1: Generate synthetic dataset
python scripts/generate_dataset.py

# Step 2: Clean and engineer features
python scripts/data_pipeline.py

# Step 3: Run comprehensive analysis (generates 25+ charts)
python analysis/hr_analysis.py

# Step 4: Generate PDF report
python scripts/generate_report.py
```

### View Dashboard

```bash
# Open the interactive dashboard in your browser
# Navigate to dashboard/index.html
# (Use a local server for best results)
python -m http.server 8000
# Then open: http://localhost:8000/dashboard/index.html
```

### Power BI Setup
See [PowerBI_Setup.md](docs/PowerBI_Setup.md) for detailed instructions.

---

## 📸 Screenshots

*Dashboard screenshots are available in the `screenshots/` directory after running the project.*

---

## 🔮 Future Improvements

- [ ] Machine learning model for attrition prediction (Random Forest, XGBoost)
- [ ] Real-time data connection via API
- [ ] Employee clustering and segmentation
- [ ] Predictive analytics for workforce planning
- [ ] A/B testing framework for HR interventions
- [ ] Automated monthly reporting pipeline
- [ ] Integration with HRIS systems

---

## ⚠️ Limitations

1. Dataset is synthetic — patterns may not fully represent real-world organizations
2. Correlations do not imply causation — further controlled analysis needed
3. Cross-sectional analysis — longitudinal data would strengthen trend conclusions
4. External factors (market conditions, industry trends) not captured
5. Self-reported satisfaction scores may have response bias
6. Power BI Desktop required for full .pbix dashboard (not available in current environment)

---

## 📄 License

This project is for portfolio and educational purposes.

---

## 🙏 Acknowledgments

Built as a comprehensive Data Analytics portfolio project demonstrating skills in:
- **Data Engineering** (Python, ETL)
- **SQL Development** (Advanced queries, star schema)
- **Data Visualization** (Charts, dashboards)
- **Business Intelligence** (KPIs, insights)
- **Report Writing** (Professional PDF)
- **Documentation** (README, data dictionary)
