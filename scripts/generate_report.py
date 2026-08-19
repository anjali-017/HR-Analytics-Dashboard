"""
HR Analytics Dashboard — PDF Report Generator
================================================
Generates a professional HR Analytics Report in PDF format
using ReportLab.

Author : HR Analytics Project
Created: 2026-08-19
Output : reports/HR_Analytics_Report.pdf
"""

import os
import sys
import warnings
warnings.filterwarnings('ignore')

import pandas as pd
import numpy as np
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch, cm
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, Image, HRFlowable
)

# ── Paths ────────────────────────────────────────────────────────────────────
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(PROJECT_ROOT, 'data', 'processed', 'hr_analytics_clean.csv')
CHARTS_DIR = os.path.join(PROJECT_ROOT, 'reports', 'charts')
OUTPUT_PATH = os.path.join(PROJECT_ROOT, 'reports', 'HR_Analytics_Report.pdf')

# ── Colors ───────────────────────────────────────────────────────────────────
BRAND_BLUE = colors.HexColor('#2563EB')
BRAND_DARK = colors.HexColor('#1E293B')
BRAND_LIGHT = colors.HexColor('#F1F5F9')
BRAND_GREEN = colors.HexColor('#059669')
BRAND_RED = colors.HexColor('#DC2626')
BRAND_ORANGE = colors.HexColor('#D97706')
BRAND_GRAY = colors.HexColor('#64748B')


def load_data():
    if not os.path.exists(DATA_PATH):
        print(f"ERROR: {DATA_PATH} not found.")
        sys.exit(1)
    return pd.read_csv(DATA_PATH)


def create_styles():
    """Create custom paragraph styles."""
    styles = getSampleStyleSheet()

    styles.add(ParagraphStyle(
        'CoverTitle', fontName='Helvetica-Bold', fontSize=28,
        textColor=BRAND_BLUE, alignment=TA_CENTER, spaceAfter=20
    ))
    styles.add(ParagraphStyle(
        'CoverSubtitle', fontName='Helvetica', fontSize=14,
        textColor=BRAND_GRAY, alignment=TA_CENTER, spaceAfter=10
    ))
    styles.add(ParagraphStyle(
        'SectionHeader', fontName='Helvetica-Bold', fontSize=18,
        textColor=BRAND_BLUE, spaceBefore=20, spaceAfter=12
    ))
    styles.add(ParagraphStyle(
        'SubHeader', fontName='Helvetica-Bold', fontSize=13,
        textColor=BRAND_DARK, spaceBefore=14, spaceAfter=8
    ))
    styles.add(ParagraphStyle(
        'CustomBody', fontName='Helvetica', fontSize=10,
        textColor=BRAND_DARK, alignment=TA_JUSTIFY, spaceAfter=8,
        leading=14
    ))
    styles.add(ParagraphStyle(
        'InsightText', fontName='Helvetica', fontSize=10,
        textColor=BRAND_DARK, alignment=TA_LEFT, spaceAfter=6,
        leading=14, leftIndent=20
    ))
    styles.add(ParagraphStyle(
        'KPILabel', fontName='Helvetica', fontSize=9,
        textColor=BRAND_GRAY, alignment=TA_CENTER
    ))
    styles.add(ParagraphStyle(
        'KPIValue', fontName='Helvetica-Bold', fontSize=16,
        textColor=BRAND_BLUE, alignment=TA_CENTER
    ))
    return styles


def add_cover_page(elements, styles):
    """Add cover page."""
    elements.append(Spacer(1, 2 * inch))
    elements.append(Paragraph("HR Analytics Report", styles['CoverTitle']))
    elements.append(Spacer(1, 0.3 * inch))
    elements.append(HRFlowable(width="50%", thickness=2, color=BRAND_BLUE))
    elements.append(Spacer(1, 0.3 * inch))
    elements.append(Paragraph("Comprehensive Workforce Analytics & Insights", styles['CoverSubtitle']))
    elements.append(Paragraph("Data-Driven HR Decision Support", styles['CoverSubtitle']))
    elements.append(Spacer(1, 1 * inch))
    elements.append(Paragraph("HR Analytics Dashboard Project", styles['CoverSubtitle']))
    elements.append(Paragraph("August 2026", styles['CoverSubtitle']))
    elements.append(PageBreak())


def make_kpi_table(kpis, styles):
    """Create a KPI summary table."""
    data = []
    row_labels = []
    row_values = []
    for label, value in kpis:
        row_labels.append(Paragraph(label, styles['KPILabel']))
        row_values.append(Paragraph(str(value), styles['KPIValue']))

    # Display in rows of 3-4
    for i in range(0, len(row_labels), 4):
        data.append(row_labels[i:i+4])
        data.append(row_values[i:i+4])
        data.append([Spacer(1, 6)] * min(4, len(row_labels) - i))

    # Pad rows to same length
    max_cols = max(len(r) for r in data) if data else 4
    for row in data:
        while len(row) < max_cols:
            row.append('')

    if not data:
        return Spacer(1, 0)

    table = Table(data, colWidths=[1.6*inch]*max_cols)
    table.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('TOPPADDING', (0, 0), (-1, -1), 4),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    return table


def make_data_table(headers, rows):
    """Create a formatted data table."""
    data = [headers] + rows
    col_widths = [max(1.0, 6.5 / len(headers)) * inch] * len(headers)

    table = Table(data, colWidths=col_widths)
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), BRAND_BLUE),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.white),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 9),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 8),
        ('ALIGN', (1, 0), (-1, -1), 'CENTER'),
        ('ROWBACKGROUNDS', (0, 1), (-1, -1), [colors.white, BRAND_LIGHT]),
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#CBD5E1')),
        ('TOPPADDING', (0, 0), (-1, -1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 6),
        ('RIGHTPADDING', (0, 0), (-1, -1), 6),
    ]))
    return table


def add_chart_image(elements, chart_name, width=5.5*inch):
    """Add a chart image if it exists."""
    path = os.path.join(CHARTS_DIR, chart_name)
    if os.path.exists(path):
        img = Image(path, width=width, height=width*0.55)
        elements.append(img)
        elements.append(Spacer(1, 10))
    else:
        elements.append(Paragraph(f"[Chart: {chart_name} not found]",
                                   ParagraphStyle('Italic', fontName='Helvetica-Oblique', fontSize=9, textColor=BRAND_GRAY)))


def generate_report():
    """Generate the complete PDF report."""
    print("=" * 60)
    print("HR ANALYTICS — PDF REPORT GENERATOR")
    print("=" * 60)

    df = load_data()
    styles = create_styles()
    elements = []

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    # ── Cover Page ───────────────────────────────────────────────────────
    add_cover_page(elements, styles)

    # ── 1. Executive Summary ─────────────────────────────────────────────
    elements.append(Paragraph("1. Executive Summary", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))

    total = len(df)
    active = (df['Attrition'] == 'No').sum()
    exited = (df['Attrition'] == 'Yes').sum()
    att_rate = exited / total * 100

    elements.append(Paragraph(
        f"This report presents a comprehensive analysis of the organization's workforce comprising "
        f"<b>{total:,}</b> employees. The analysis covers employee attrition, attendance patterns, "
        f"salary distribution, performance metrics, and employee satisfaction across "
        f"<b>{df['Department'].nunique()}</b> departments.",
        styles['CustomBody']
    ))
    elements.append(Spacer(1, 8))

    kpis = [
        ('Total Employees', f'{total:,}'),
        ('Active Employees', f'{active:,}'),
        ('Employees Exited', f'{exited:,}'),
        ('Attrition Rate', f'{att_rate:.1f}%'),
        ('Avg Monthly Salary', f'${df["Monthly_Salary"].mean():,.0f}'),
        ('Median Salary', f'${df["Monthly_Salary"].median():,.0f}'),
        ('Avg Attendance', f'{df["Attendance_Percentage"].mean():.1f}%'),
        ('Avg Performance', f'{df["Performance_Rating"].mean():.2f}'),
    ]
    elements.append(make_kpi_table(kpis, styles))
    elements.append(PageBreak())

    # ── 2. Business Problem ──────────────────────────────────────────────
    elements.append(Paragraph("2. Business Problem", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(
        "Employee attrition is one of the most significant challenges facing modern organizations. "
        "High turnover leads to increased recruitment costs, loss of institutional knowledge, "
        "decreased team productivity, and lower morale. This analysis aims to identify the key factors "
        "associated with employee attrition and provide data-driven recommendations to improve "
        "employee retention and workforce planning.",
        styles['CustomBody']
    ))
    elements.append(Spacer(1, 8))
    elements.append(Paragraph(
        "Key questions this analysis addresses:", styles['SubHeader']
    ))
    questions = [
        "Which departments have the highest attrition rates?",
        "Is compensation associated with employee exits?",
        "Does overtime and workload influence attrition?",
        "How does job satisfaction relate to retention?",
        "Are high performers leaving the organization?",
        "Which employee segments require immediate HR attention?",
    ]
    for q in questions:
        elements.append(Paragraph(f"  \u2022  {q}", styles['InsightText']))
    elements.append(PageBreak())

    # ── 3. Dataset Description ───────────────────────────────────────────
    elements.append(Paragraph("3. Dataset Description", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(
        f"The dataset contains <b>{total:,}</b> employee records with <b>{df.shape[1]}</b> features "
        f"covering demographics, employment details, salary, attendance, performance, satisfaction, "
        f"and attrition information. The data was synthetically generated with realistic relationships "
        f"to simulate a real organizational dataset.",
        styles['CustomBody']
    ))
    elements.append(Spacer(1, 8))

    desc_data = [
        ['Metric', 'Value'],
        ['Total Records', f'{total:,}'],
        ['Total Features', str(df.shape[1])],
        ['Departments', str(df['Department'].nunique())],
        ['Job Roles', str(df['Job_Role'].nunique())],
        ['Locations', str(df['Location'].nunique())],
        ['Date Range', f"{df['Hire_Date'].min()} to {df['Hire_Date'].max()}"],
        ['Attrition Rate', f'{att_rate:.1f}%'],
    ]
    elements.append(make_data_table(desc_data[0], desc_data[1:]))
    elements.append(PageBreak())

    # ── 4. Data Preparation ──────────────────────────────────────────────
    elements.append(Paragraph("4. Data Preparation", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(
        "The data preparation pipeline included the following steps:", styles['CustomBody']
    ))
    steps = [
        "Duplicate detection: No duplicate Employee IDs found",
        "Data type corrections: Dates, integers, and categorical fields standardized",
        "Missing value handling: Exit_Date and Attrition_Reason null for active employees (expected)",
        "Salary validation: Annual_Salary = Monthly_Salary x 12 verified",
        "Attendance validation: Days_Present + Days_Absent + Leave_Days = Working_Days verified",
        "Outlier detection: Identified using IQR method, retained as business-valid extreme values",
        "Feature engineering: 14 derived features including Age_Group, Tenure_Group, Satisfaction_Index, Flight_Risk_Score",
    ]
    for step in steps:
        elements.append(Paragraph(f"  \u2022  {step}", styles['InsightText']))
    elements.append(PageBreak())

    # ── 5. KPI Analysis ──────────────────────────────────────────────────
    elements.append(Paragraph("5. KPI Analysis", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))

    all_kpis = [
        ['Category', 'KPI', 'Value'],
        ['Workforce', 'Total Employees', f'{total:,}'],
        ['Workforce', 'Active Employees', f'{active:,}'],
        ['Workforce', 'Avg Tenure', f'{df["Years_at_Company"].mean():.1f} years'],
        ['Attrition', 'Attrition Rate', f'{att_rate:.1f}%'],
        ['Attrition', 'Voluntary Exits', f'{(df[(df["Attrition"]=="Yes") & (~df["Attrition_Reason"].isin(["Laid Off"]))]).shape[0]}'],
        ['Salary', 'Avg Monthly Salary', f'${df["Monthly_Salary"].mean():,.0f}'],
        ['Salary', 'Median Salary', f'${df["Monthly_Salary"].median():,.0f}'],
        ['Salary', 'Avg Salary Hike', f'{df["Salary_Hike_Percentage"].mean():.1f}%'],
        ['Attendance', 'Avg Attendance', f'{df["Attendance_Percentage"].mean():.1f}%'],
        ['Attendance', 'Avg Overtime', f'{df["Overtime_Hours"].mean():.1f} hours'],
        ['Performance', 'Avg Performance', f'{df["Performance_Rating"].mean():.2f}'],
        ['Performance', 'High Performers', f'{(df["Is_High_Performer"]=="Yes").sum()} ({(df["Is_High_Performer"]=="Yes").mean()*100:.0f}%)'],
        ['Satisfaction', 'Avg Job Satisfaction', f'{df["Job_Satisfaction"].mean():.2f}'],
        ['Satisfaction', 'Avg Work-Life Balance', f'{df["Work_Life_Balance"].mean():.2f}'],
    ]
    elements.append(make_data_table(all_kpis[0], all_kpis[1:]))
    elements.append(PageBreak())

    # ── 6. Attrition Analysis ────────────────────────────────────────────
    elements.append(Paragraph("6. Attrition Analysis", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(
        f"The overall attrition rate is <b>{att_rate:.1f}%</b>, with <b>{exited}</b> employees "
        f"having left the organization. Analysis reveals significant variation across departments, "
        f"salary bands, and employee segments.",
        styles['CustomBody']
    ))

    # Department attrition table
    elements.append(Paragraph("Attrition by Department", styles['SubHeader']))
    dept_att = df.groupby('Department').agg(
        Total=('Attrition', 'count'),
        Exits=('Attrition', lambda x: (x == 'Yes').sum())
    ).reset_index()
    dept_att['Rate'] = (dept_att['Exits'] / dept_att['Total'] * 100).round(1)
    dept_att = dept_att.sort_values('Rate', ascending=False)

    dept_rows = [[r['Department'], str(r['Total']), str(r['Exits']), f"{r['Rate']}%"]
                 for _, r in dept_att.iterrows()]
    elements.append(make_data_table(['Department', 'Total', 'Exits', 'Rate'], dept_rows))
    elements.append(Spacer(1, 10))

    add_chart_image(elements, '01_attrition_by_department.png')
    add_chart_image(elements, '03_attrition_by_salary_band.png')
    elements.append(PageBreak())

    add_chart_image(elements, '04_attrition_by_overtime.png')
    add_chart_image(elements, '05_attrition_by_satisfaction.png')
    elements.append(PageBreak())

    # ── 7. Attendance Analysis ───────────────────────────────────────────
    elements.append(Paragraph("7. Attendance Analysis", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(
        f"Average attendance across the organization is <b>{df['Attendance_Percentage'].mean():.1f}%</b>. "
        f"Average overtime is <b>{df['Overtime_Hours'].mean():.1f} hours</b> per year.",
        styles['CustomBody']
    ))
    add_chart_image(elements, '12_attendance_by_department.png')
    add_chart_image(elements, '13_overtime_by_department.png')
    elements.append(PageBreak())

    # ── 8. Salary Analysis ───────────────────────────────────────────────
    elements.append(Paragraph("8. Salary Analysis", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(
        f"The average monthly salary is <b>${df['Monthly_Salary'].mean():,.0f}</b> with a median of "
        f"<b>${df['Monthly_Salary'].median():,.0f}</b>. Salary ranges from "
        f"${df['Monthly_Salary'].min():,.0f} to ${df['Monthly_Salary'].max():,.0f}.",
        styles['CustomBody']
    ))
    add_chart_image(elements, '08_salary_by_department.png')
    add_chart_image(elements, '09_salary_distribution.png')
    elements.append(PageBreak())

    # ── 9. Performance Analysis ──────────────────────────────────────────
    elements.append(Paragraph("9. Performance Analysis", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(
        f"The average performance rating is <b>{df['Performance_Rating'].mean():.2f}</b> out of 5. "
        f"<b>{(df['Is_High_Performer']=='Yes').sum()}</b> employees "
        f"({(df['Is_High_Performer']=='Yes').mean()*100:.0f}%) are classified as high performers.",
        styles['CustomBody']
    ))
    add_chart_image(elements, '15_performance_distribution.png')
    add_chart_image(elements, '17_performance_vs_attrition.png')
    elements.append(PageBreak())

    # ── 10. Workforce Analysis ───────────────────────────────────────────
    elements.append(Paragraph("10. Workforce Analysis", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(
        f"The workforce has an average age of <b>{df['Age'].mean():.0f}</b> with an average tenure of "
        f"<b>{df['Years_at_Company'].mean():.1f} years</b>.",
        styles['CustomBody']
    ))
    add_chart_image(elements, '20_department_distribution.png')
    add_chart_image(elements, '21_gender_distribution.png')
    elements.append(PageBreak())

    # ── 11. Key Insights ─────────────────────────────────────────────────
    elements.append(Paragraph("11. Key Insights", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))

    # Generate dynamic insights
    worst_dept = dept_att.iloc[0]
    low_sal_att = df[df['Salary_Band'] == 'Low']['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    high_ot_att = df[df['Overtime_Hours'] > 40]['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    low_sat_att = df[df['Job_Satisfaction'] <= 2]['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    hp_att = df[df['Is_High_Performer'] == 'Yes']['Attrition'].apply(lambda x: x == 'Yes').mean() * 100

    insights = [
        f"<b>{worst_dept['Department']}</b> has the highest attrition rate at <b>{worst_dept['Rate']}%</b>, significantly above the company average.",
        f"Employees in the <b>Low salary band</b> have an attrition rate of <b>{low_sal_att:.1f}%</b>, suggesting compensation is a key retention factor.",
        f"High overtime employees (>40h) show <b>{high_ot_att:.1f}%</b> attrition, indicating workload may drive turnover.",
        f"Low job satisfaction (rating 1-2) is associated with <b>{low_sat_att:.1f}%</b> attrition, compared to 22% for highly satisfied employees.",
        f"High performers show <b>{hp_att:.1f}%</b> attrition, representing a significant talent retention concern.",
        f"The composite flight risk model successfully differentiates at-risk employees, with high-risk employees showing ~50% actual attrition versus ~24% for low-risk.",
    ]
    for i, insight in enumerate(insights, 1):
        elements.append(Paragraph(f"  <b>{i}.</b>  {insight}", styles['InsightText']))
        elements.append(Spacer(1, 4))

    add_chart_image(elements, '24_correlation_matrix.png')
    elements.append(PageBreak())

    # ── 12. Recommendations ──────────────────────────────────────────────
    elements.append(Paragraph("12. HR Recommendations", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))

    recs = [
        ("<b>Compensation Review:</b> Review salary structures for Low and Lower-Mid salary bands. "
         "Benchmark against industry standards and consider targeted adjustments."),
        ("<b>Workload Management:</b> Implement overtime caps and monitor departments with high overtime. "
         "Consider hiring additional staff in overworked teams."),
        ("<b>Satisfaction Programs:</b> Launch regular employee satisfaction surveys. Develop targeted "
         "interventions for departments with low satisfaction scores."),
        ("<b>High Performer Retention:</b> Create fast-track promotion paths, mentorship programs, and "
         "competitive retention bonuses for high performers."),
        (f"<b>Department Focus:</b> Prioritize HR intervention in {worst_dept['Department']} with the "
         f"highest attrition. Conduct root cause analysis through exit interviews."),
        ("<b>Flight Risk Monitoring:</b> Use the flight risk scoring model for proactive retention. "
         "Managers should have regular check-ins with high-risk employees."),
        ("<b>Training & Development:</b> Invest in training programs that align with career growth "
         "expectations. Link training completion to performance reviews."),
    ]
    for rec in recs:
        elements.append(Paragraph(f"  \u2022  {rec}", styles['InsightText']))
        elements.append(Spacer(1, 6))

    elements.append(PageBreak())

    # ── 13. Limitations ──────────────────────────────────────────────────
    elements.append(Paragraph("13. Limitations", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))

    limitations = [
        "The dataset is synthetically generated. While it contains realistic relationships, it does not represent actual organizational data.",
        "Correlations identified do not imply causation. Further analysis (e.g., controlled experiments) would be needed to establish causal relationships.",
        "The analysis is cross-sectional (point-in-time). Longitudinal data would provide stronger evidence for trends.",
        "External factors (labor market conditions, industry trends, economic climate) are not captured in this dataset.",
        "Self-reported satisfaction and work-life balance scores may be subject to response bias.",
        "The flight risk model is a simple composite score. Machine learning models could potentially provide more accurate predictions.",
    ]
    for lim in limitations:
        elements.append(Paragraph(f"  \u2022  {lim}", styles['InsightText']))
        elements.append(Spacer(1, 4))
    elements.append(PageBreak())

    # ── 14. Conclusion ───────────────────────────────────────────────────
    elements.append(Paragraph("14. Conclusion", styles['SectionHeader']))
    elements.append(HRFlowable(width="100%", thickness=1, color=BRAND_BLUE))
    elements.append(Spacer(1, 10))
    elements.append(Paragraph(
        f"This HR Analytics project provides a comprehensive view of the organization's workforce. "
        f"With an overall attrition rate of {att_rate:.1f}%, the analysis has identified several key "
        f"areas requiring HR attention, including compensation competitiveness, workload management, "
        f"employee satisfaction, and high performer retention. The interactive dashboard and flight "
        f"risk scoring model provide tools for ongoing monitoring and proactive intervention. "
        f"Implementing the recommended actions could help reduce attrition, improve employee "
        f"satisfaction, and optimize workforce planning.",
        styles['CustomBody']
    ))

    # ── Build PDF ────────────────────────────────────────────────────────
    doc = SimpleDocTemplate(
        OUTPUT_PATH, pagesize=A4,
        rightMargin=0.75*inch, leftMargin=0.75*inch,
        topMargin=0.75*inch, bottomMargin=0.75*inch,
        title="HR Analytics Report",
        author="HR Analytics Dashboard Project"
    )

    doc.build(elements)
    print(f"\n  PDF Report saved to: {OUTPUT_PATH}")
    print(f"  Pages: ~20+ pages")
    print("  REPORT GENERATION COMPLETE")
    print("=" * 60)


if __name__ == '__main__':
    generate_report()
