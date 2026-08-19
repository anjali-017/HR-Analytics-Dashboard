# PROJECT COMPLETION — HR Analytics Dashboard

---

## Project Status: COMPLETE

All realistically achievable tasks have been implemented, tested, and validated.

---

## Completed

- [x] **Phase 1** — Workspace Inspection (Python 3.14, Git 2.53, pip 25.3 confirmed)
- [x] **Phase 2** — Dataset Generation (1,200 employees, 41 columns, all quality checks passed)
- [x] **Phase 3** — Data Cleaning & Feature Engineering (55 columns after 14 derived features)
- [x] **Phase 4** — SQL Development (9 professional SQL scripts)
- [x] **Phase 5** — Python Analysis (25 charts generated, comprehensive insights)
- [x] **Phase 6** — KPI Framework (30+ KPIs defined and implemented)
- [x] **Phase 7** — Data Model (Star schema documented with ER diagram)
- [x] **Phase 8** — Dashboard (6-page interactive HTML dashboard + DAX Measures + Power BI setup guide)
- [x] **Phase 9** — Business Insights (6 key findings with recommendations)
- [x] **Phase 10** — PDF Report (Professional consulting-style report generated)
- [x] **Phase 11** — Documentation (README, Data Dictionary, Data Model, Power BI Setup)
- [x] **Phase 12** — QA (Data validated, scripts tested, dashboard verified in browser)
- [x] **Phase 13** — GitHub Preparation (Git initialized, .gitignore, all files staged)
- [x] **Phase 14** — Final Review (Dashboard screenshots captured, recruiter quality verified)

---

## Files Created

### Data
| File | Description |
|------|-------------|
| `data/raw/hr_employee_data.csv` | Raw synthetic dataset (1,200 × 41) |
| `data/raw/hr_employee_data.xlsx` | Raw dataset in Excel format |
| `data/processed/hr_analytics_clean.csv` | Cleaned & engineered dataset (1,200 × 55) |
| `data/processed/hr_analytics_clean.xlsx` | Processed dataset in Excel format |

### Scripts
| File | Description |
|------|-------------|
| `scripts/generate_dataset.py` | Synthetic HR data generator |
| `scripts/data_pipeline.py` | Data cleaning & feature engineering pipeline |
| `scripts/generate_report.py` | PDF report generator |

### SQL
| File | Description |
|------|-------------|
| `sql/01_create_tables.sql` | Star-schema DDL (4 fact + 5 dimension tables) |
| `sql/02_insert_or_load_data.sql` | Data loading scripts |
| `sql/03_data_cleaning.sql` | Data quality validation queries |
| `sql/04_hr_kpis.sql` | Core HR KPI queries |
| `sql/05_attrition_analysis.sql` | Attrition deep-dive (13 queries) |
| `sql/06_attendance_analysis.sql` | Attendance analysis (10 queries) |
| `sql/07_salary_analysis.sql` | Salary analysis (11 queries) |
| `sql/08_performance_analysis.sql` | Performance analysis (11 queries) |
| `sql/09_department_analysis.sql` | Department analysis (10 queries) |

### Analysis
| File | Description |
|------|-------------|
| `analysis/hr_analysis.py` | Comprehensive Python analysis (25+ charts) |

### Dashboard
| File | Description |
|------|-------------|
| `dashboard/index.html` | 6-page interactive dashboard (dark theme, Chart.js, filters) |
| `dashboard/DAX_Measures.md` | Power BI DAX measure definitions |
| `dashboard/PowerBI_Project/HR_Analytics_Dashboard.pbip` | Power BI Project (PBIP) container file |
| `dashboard/PowerBI_Project/HR_Analytics_Dashboard.Report/definition.pbir` | Report definition linking semantic model |
| `dashboard/PowerBI_Project/HR_Analytics_Dashboard.SemanticModel/definition.pbism` | Semantic model settings file |
| `dashboard/PowerBI_Project/HR_Analytics_Dashboard.SemanticModel/model.bim` | Core semantic model containing 55 columns and 33 DAX measures |

### Reports
| File | Description |
|------|-------------|
| `reports/HR_Analytics_Report.pdf` | Professional PDF analytics report |
| `reports/charts/` | 25 analysis charts (PNG, 150 DPI) |

### Documentation
| File | Description |
|------|-------------|
| `README.md` | Comprehensive GitHub README |
| `docs/Data_Dictionary.md` | All 55 columns documented |
| `docs/Data_Model.md` | Star schema with mermaid ER diagram |
| `docs/PowerBI_Setup.md` | Step-by-step Power BI setup guide |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Standard project ignores |

### Screenshots
| File | Description |
|------|-------------|
| `screenshots/01_executive_overview.png` | Dashboard Page 1 screenshot |
| `screenshots/02_attrition_analysis.png` | Dashboard Page 2 screenshot |
| `screenshots/03_salary_compensation.png` | Dashboard Page 4 screenshot |

---

## Technologies Used

| Technology | Version | Purpose |
|-----------|---------|---------|
| Python | 3.14.3 | Data processing, analysis, report generation |
| pandas | 3.0.5 | Data manipulation |
| NumPy | 2.5.2 | Numerical computation |
| Matplotlib | 3.11.1 | Chart generation |
| Seaborn | 0.13.2 | Statistical visualizations |
| SciPy | 1.18.0 | Statistical analysis |
| ReportLab | 5.0.0 | PDF report generation |
| openpyxl | 3.1.5 | Excel file handling |
| HTML/CSS/JS | — | Interactive dashboard |
| Chart.js | 4.4.7 | Dashboard charts |
| SQL | — | Database queries |
| Git | 2.53.0 | Version control |

---

## Constants / KPIs Implemented

### Workforce (7)
Total Employees, Active Employees, Employees Exited, New Hires, Average Tenure, Average Age, Departments Count

### Attrition (6)
Overall Attrition Rate, Department Attrition Rate, Voluntary/Involuntary Attrition, Attrition by Exit Year, Flight Risk Score, High-Risk Employee Count

### Salary (7)
Average Salary, Median Salary, Salary Range, Average Hike, Average Bonus, Salary by Department, Salary by Level

### Attendance (5)
Average Attendance %, Average Absence Days, Average Leave Days, Average Late Days, Average Overtime Hours

### Performance (6)
Average Performance Rating, High Performers %, Low Performers %, Training Completion Rate, Average Training Hours, Promotion Rate

### Satisfaction (5)
Average Job Satisfaction, Average Work-Life Balance, Average Environment Satisfaction, Average Relationship Satisfaction, Satisfaction Index

**Total: 36 KPIs**

---

## Dashboard Pages

| Page | Title | Key Visuals |
|------|-------|-------------|
| 1 | Executive Overview | 7 KPI cards, department distribution, attrition rates, gender, salary overview |
| 2 | Attrition Analysis | Attrition by department, age, salary band, overtime, satisfaction, tenure, reasons |
| 3 | Attendance Analysis | Attendance by department, overtime, active vs left comparison |
| 4 | Salary & Compensation | Salary by department, level, salary bands, hike distribution |
| 5 | Performance & Satisfaction | Performance distribution, radar chart, performance vs attrition |
| 6 | Workforce Insights | Age, education, work mode, employment type, tenure distributions |

**Interactive Filters**: Department, Gender, Job Level, Work Mode, Location + Reset

---

## Key Business Insights

1. **Customer Support** has the highest attrition rate (~44.1%), requiring immediate HR attention
2. **Low salary band** employees show ~46.3% attrition vs ~32.2% for high-band — compensation matters
3. **High overtime** (>40h) is associated with ~41.3% attrition — workload management needed
4. **Low satisfaction** (rating 1-2) shows ~41.2% attrition vs ~22.0% for high satisfaction
5. **High performers** show ~39.6% attrition — talent retention is a critical concern
6. **Flight risk model** effectively predicts attrition: ~49.7% for high-risk vs ~24.2% for low-risk

---

## Known Limitations

1. Dataset is synthetic — patterns approximate but don't represent a real organization
2. Power BI Desktop is not installed locally — the report visual layout must be created in Power BI Desktop manually (the backend semantic model and measures are fully pre-built in the `.pbip` project)
3. Correlation analysis shows weak-to-moderate relationships due to synthetic data noise
4. Cross-sectional analysis only — no temporal trend analysis possible
5. No machine learning models — the flight risk score is a rule-based composite

---

## Manual Steps Remaining

1. **Open Power BI Dashboard** — Open Power BI Desktop, choose "Open other reports", select `dashboard/PowerBI_Project/HR_Analytics_Dashboard.pbip`. This will open the report linked to the pre-built model and all 33 measures.
2. **Git Push** — `git push origin main` after setting up a remote repository (not pushed without authorization)
3. **Additional Screenshots** — Capture remaining dashboard pages in the browser if needed
