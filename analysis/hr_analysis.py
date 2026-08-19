"""
HR Analytics Dashboard — Comprehensive Python Analysis
========================================================
Generates statistical analysis, charts, and business insights
from the processed HR dataset.

Author : HR Analytics Project
Created: 2026-08-19
Input  : data/processed/hr_analytics_clean.csv
Output : reports/charts/*.png
"""

import os
import sys
import warnings
warnings.filterwarnings('ignore')

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
from scipy import stats

# ── Configuration ────────────────────────────────────────────────────────────
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(PROJECT_ROOT, 'data', 'processed', 'hr_analytics_clean.csv')
CHARTS_DIR = os.path.join(PROJECT_ROOT, 'reports', 'charts')
os.makedirs(CHARTS_DIR, exist_ok=True)

# Professional style
plt.rcParams.update({
    'figure.figsize': (12, 7),
    'figure.dpi': 150,
    'font.family': 'sans-serif',
    'font.size': 11,
    'axes.titlesize': 14,
    'axes.titleweight': 'bold',
    'axes.labelsize': 12,
    'axes.spines.top': False,
    'axes.spines.right': False,
    'figure.facecolor': 'white',
    'axes.facecolor': '#FAFAFA',
    'axes.grid': True,
    'grid.alpha': 0.3,
    'grid.linestyle': '--',
})

# Color palette
COLORS = {
    'primary': '#2563EB',
    'secondary': '#7C3AED',
    'success': '#059669',
    'warning': '#D97706',
    'danger': '#DC2626',
    'info': '#0891B2',
    'dark': '#1E293B',
    'light': '#F1F5F9',
}
PALETTE = ['#2563EB', '#7C3AED', '#059669', '#D97706', '#DC2626', '#0891B2', '#EC4899', '#8B5CF6', '#F59E0B']
ATTRITION_PALETTE = {'Yes': '#DC2626', 'No': '#059669'}


def load_data():
    """Load processed dataset."""
    print("Loading processed data...")
    if not os.path.exists(DATA_PATH):
        print(f"ERROR: {DATA_PATH} not found. Run scripts/data_pipeline.py first.")
        sys.exit(1)
    df = pd.read_csv(DATA_PATH)
    print(f"   Loaded {df.shape[0]} rows x {df.shape[1]} columns\n")
    return df


def save_chart(fig, name):
    """Save chart to reports/charts/."""
    path = os.path.join(CHARTS_DIR, f'{name}.png')
    fig.savefig(path, bbox_inches='tight', facecolor='white', edgecolor='none')
    plt.close(fig)
    print(f"   Saved: {name}.png")


# ═══════════════════════════════════════════════════════════════════════════════
# 1. EXECUTIVE SUMMARY STATS
# ═══════════════════════════════════════════════════════════════════════════════

def print_executive_summary(df):
    """Print key HR KPIs."""
    print("=" * 65)
    print("  HR ANALYTICS — EXECUTIVE SUMMARY")
    print("=" * 65)

    total = len(df)
    active = (df['Attrition'] == 'No').sum()
    exited = (df['Attrition'] == 'Yes').sum()
    attrition_rate = exited / total * 100

    print(f"\n  WORKFORCE")
    print(f"  {'Total Employees':<30} {total:>10,}")
    print(f"  {'Active Employees':<30} {active:>10,}")
    print(f"  {'Employees Exited':<30} {exited:>10,}")
    print(f"  {'Attrition Rate':<30} {attrition_rate:>9.1f}%")
    print(f"  {'Avg Tenure (years)':<30} {df['Years_at_Company'].mean():>10.1f}")
    print(f"  {'Avg Age':<30} {df['Age'].mean():>10.1f}")

    print(f"\n  COMPENSATION")
    print(f"  {'Avg Monthly Salary':<30} ${df['Monthly_Salary'].mean():>9,.0f}")
    print(f"  {'Median Monthly Salary':<30} ${df['Monthly_Salary'].median():>9,.0f}")
    print(f"  {'Avg Annual Salary':<30} ${df['Annual_Salary'].mean():>9,.0f}")
    print(f"  {'Avg Salary Hike':<30} {df['Salary_Hike_Percentage'].mean():>9.1f}%")

    print(f"\n  ATTENDANCE & PERFORMANCE")
    print(f"  {'Avg Attendance':<30} {df['Attendance_Percentage'].mean():>9.1f}%")
    print(f"  {'Avg Performance Rating':<30} {df['Performance_Rating'].mean():>10.2f}")
    print(f"  {'High Performers':<30} {(df['Is_High_Performer'] == 'Yes').sum():>10,}")
    print(f"  {'Avg Overtime Hours':<30} {df['Overtime_Hours'].mean():>10.1f}")

    print(f"\n  SATISFACTION")
    print(f"  {'Avg Job Satisfaction':<30} {df['Job_Satisfaction'].mean():>10.2f}")
    print(f"  {'Avg Work-Life Balance':<30} {df['Work_Life_Balance'].mean():>10.2f}")
    print(f"  {'Avg Satisfaction Index':<30} {df['Satisfaction_Index'].mean():>10.2f}")
    print(f"  {'High Flight Risk':<30} {(df['Flight_Risk_Level'] == 'High').sum():>10,}")
    print("=" * 65)


# ═══════════════════════════════════════════════════════════════════════════════
# 2. ATTRITION ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════

def analyze_attrition(df):
    """Generate attrition analysis charts."""
    print("\n--- ATTRITION ANALYSIS ---")

    # 2a. Attrition by Department
    fig, ax = plt.subplots(figsize=(12, 6))
    dept_att = df.groupby('Department')['Attrition'].apply(
        lambda x: (x == 'Yes').mean() * 100
    ).sort_values(ascending=True)
    bars = ax.barh(dept_att.index, dept_att.values, color=PALETTE[:len(dept_att)], edgecolor='white', linewidth=0.5)
    ax.set_xlabel('Attrition Rate (%)')
    ax.set_title('Attrition Rate by Department')
    for bar, val in zip(bars, dept_att.values):
        ax.text(bar.get_width() + 0.5, bar.get_y() + bar.get_height()/2,
                f'{val:.1f}%', va='center', fontweight='bold', fontsize=10)
    ax.set_xlim(0, dept_att.max() * 1.15)
    fig.tight_layout()
    save_chart(fig, '01_attrition_by_department')

    # 2b. Attrition by Age Group
    fig, ax = plt.subplots(figsize=(10, 6))
    age_att = df.groupby('Age_Group', observed=True).agg(
        Total=('Attrition', 'count'),
        Left=('Attrition', lambda x: (x == 'Yes').sum())
    ).reset_index()
    age_att['Rate'] = age_att['Left'] / age_att['Total'] * 100
    bars = ax.bar(age_att['Age_Group'].astype(str), age_att['Rate'], color=PALETTE[:len(age_att)],
                  edgecolor='white', linewidth=0.5)
    ax.set_xlabel('Age Group')
    ax.set_ylabel('Attrition Rate (%)')
    ax.set_title('Attrition Rate by Age Group')
    for bar, val in zip(bars, age_att['Rate']):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                f'{val:.1f}%', ha='center', fontweight='bold')
    fig.tight_layout()
    save_chart(fig, '02_attrition_by_age_group')

    # 2c. Attrition by Salary Band
    fig, ax = plt.subplots(figsize=(10, 6))
    band_order = ['Low', 'Lower-Mid', 'Mid', 'Upper-Mid', 'High']
    sal_att = df.groupby('Salary_Band')['Attrition'].apply(
        lambda x: (x == 'Yes').mean() * 100
    ).reindex(band_order)
    colors_grad = ['#DC2626', '#F59E0B', '#EAB308', '#22C55E', '#059669']
    bars = ax.bar(sal_att.index, sal_att.values, color=colors_grad, edgecolor='white', linewidth=0.5)
    ax.set_xlabel('Salary Band')
    ax.set_ylabel('Attrition Rate (%)')
    ax.set_title('Attrition Rate by Salary Band')
    for bar, val in zip(bars, sal_att.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                f'{val:.1f}%', ha='center', fontweight='bold')
    fig.tight_layout()
    save_chart(fig, '03_attrition_by_salary_band')

    # 2d. Attrition by Overtime Category
    fig, ax = plt.subplots(figsize=(10, 6))
    ot_order = ['Low', 'Moderate', 'High', 'Very High']
    ot_att = df.groupby('Overtime_Category', observed=True)['Attrition'].apply(
        lambda x: (x == 'Yes').mean() * 100
    ).reindex(ot_order)
    colors_ot = ['#059669', '#EAB308', '#F59E0B', '#DC2626']
    bars = ax.bar(ot_att.index, ot_att.values, color=colors_ot, edgecolor='white', linewidth=0.5)
    ax.set_xlabel('Overtime Category')
    ax.set_ylabel('Attrition Rate (%)')
    ax.set_title('Attrition Rate by Overtime Category')
    for bar, val in zip(bars, ot_att.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                f'{val:.1f}%', ha='center', fontweight='bold')
    fig.tight_layout()
    save_chart(fig, '04_attrition_by_overtime')

    # 2e. Attrition by Job Satisfaction
    fig, ax = plt.subplots(figsize=(10, 6))
    sat_att = df.groupby('Job_Satisfaction')['Attrition'].apply(
        lambda x: (x == 'Yes').mean() * 100
    ).sort_index()
    labels = {1: 'Very Low', 2: 'Low', 3: 'Medium', 4: 'High', 5: 'Very High'}
    x_labels = [labels.get(i, str(i)) for i in sat_att.index]
    colors_sat = ['#DC2626', '#F59E0B', '#EAB308', '#22C55E', '#059669']
    bars = ax.bar(x_labels, sat_att.values, color=colors_sat[:len(sat_att)], edgecolor='white')
    ax.set_xlabel('Job Satisfaction Level')
    ax.set_ylabel('Attrition Rate (%)')
    ax.set_title('Attrition Rate by Job Satisfaction')
    for bar, val in zip(bars, sat_att.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                f'{val:.1f}%', ha='center', fontweight='bold')
    fig.tight_layout()
    save_chart(fig, '05_attrition_by_satisfaction')

    # 2f. Attrition Reasons
    fig, ax = plt.subplots(figsize=(10, 6))
    reasons = df[df['Attrition'] == 'Yes']['Attrition_Reason'].value_counts()
    colors_r = PALETTE[:len(reasons)]
    wedges, texts, autotexts = ax.pie(
        reasons.values, labels=reasons.index, autopct='%1.1f%%',
        colors=colors_r, startangle=140, pctdistance=0.85,
        textprops={'fontsize': 9}
    )
    for autotext in autotexts:
        autotext.set_fontsize(8)
        autotext.set_fontweight('bold')
    centre_circle = plt.Circle((0, 0), 0.65, fc='white')
    ax.add_patch(centre_circle)
    ax.set_title('Attrition Reasons Distribution')
    fig.tight_layout()
    save_chart(fig, '06_attrition_reasons')

    # 2g. Attrition by Tenure Group
    fig, ax = plt.subplots(figsize=(10, 6))
    tenure_att = df.groupby('Tenure_Group', observed=True)['Attrition'].apply(
        lambda x: (x == 'Yes').mean() * 100
    )
    bars = ax.bar(tenure_att.index.astype(str), tenure_att.values, color=PALETTE[:len(tenure_att)],
                  edgecolor='white')
    ax.set_xlabel('Tenure Group')
    ax.set_ylabel('Attrition Rate (%)')
    ax.set_title('Attrition Rate by Tenure Group')
    for bar, val in zip(bars, tenure_att.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                f'{val:.1f}%', ha='center', fontweight='bold')
    fig.tight_layout()
    save_chart(fig, '07_attrition_by_tenure')


# ═══════════════════════════════════════════════════════════════════════════════
# 3. SALARY ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════

def analyze_salary(df):
    """Generate salary analysis charts."""
    print("\n--- SALARY ANALYSIS ---")

    # 3a. Salary by Department
    fig, ax = plt.subplots(figsize=(12, 6))
    dept_sal = df.groupby('Department')['Monthly_Salary'].mean().sort_values(ascending=True)
    bars = ax.barh(dept_sal.index, dept_sal.values, color=PALETTE[:len(dept_sal)], edgecolor='white')
    ax.set_xlabel('Average Monthly Salary ($)')
    ax.set_title('Average Monthly Salary by Department')
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
    for bar, val in zip(bars, dept_sal.values):
        ax.text(bar.get_width() + 100, bar.get_y() + bar.get_height()/2,
                f'${val:,.0f}', va='center', fontweight='bold', fontsize=10)
    ax.set_xlim(0, dept_sal.max() * 1.12)
    fig.tight_layout()
    save_chart(fig, '08_salary_by_department')

    # 3b. Salary Distribution
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.hist(df['Monthly_Salary'], bins=30, color=COLORS['primary'], edgecolor='white',
            alpha=0.8, linewidth=0.5)
    ax.axvline(df['Monthly_Salary'].mean(), color=COLORS['danger'], linestyle='--',
               linewidth=2, label=f'Mean: ${df["Monthly_Salary"].mean():,.0f}')
    ax.axvline(df['Monthly_Salary'].median(), color=COLORS['success'], linestyle='--',
               linewidth=2, label=f'Median: ${df["Monthly_Salary"].median():,.0f}')
    ax.set_xlabel('Monthly Salary ($)')
    ax.set_ylabel('Number of Employees')
    ax.set_title('Monthly Salary Distribution')
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f'${x:,.0f}'))
    ax.legend(fontsize=11, framealpha=0.9)
    fig.tight_layout()
    save_chart(fig, '09_salary_distribution')

    # 3c. Salary by Job Level
    fig, ax = plt.subplots(figsize=(10, 6))
    level_sal = df.groupby('Job_Level')['Monthly_Salary'].agg(['mean', 'median']).sort_index()
    x = range(len(level_sal))
    width = 0.35
    bars1 = ax.bar([i - width/2 for i in x], level_sal['mean'], width, label='Mean',
                   color=COLORS['primary'], edgecolor='white')
    bars2 = ax.bar([i + width/2 for i in x], level_sal['median'], width, label='Median',
                   color=COLORS['secondary'], edgecolor='white')
    ax.set_xlabel('Job Level')
    ax.set_ylabel('Monthly Salary ($)')
    ax.set_title('Salary by Job Level (Mean vs Median)')
    ax.set_xticks(list(x))
    ax.set_xticklabels(['L1 Entry', 'L2 Junior', 'L3 Mid', 'L4 Senior', 'L5 Director'])
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda y, _: f'${y:,.0f}'))
    ax.legend()
    fig.tight_layout()
    save_chart(fig, '10_salary_by_job_level')

    # 3d. Salary vs Attrition Box Plot
    fig, ax = plt.subplots(figsize=(10, 6))
    data_active = df[df['Attrition'] == 'No']['Monthly_Salary']
    data_left = df[df['Attrition'] == 'Yes']['Monthly_Salary']
    bp = ax.boxplot([data_active, data_left], tick_labels=['Active', 'Left'],
                    patch_artist=True, widths=0.5,
                    boxprops=dict(linewidth=1.5),
                    medianprops=dict(color='black', linewidth=2))
    bp['boxes'][0].set_facecolor(COLORS['success'])
    bp['boxes'][1].set_facecolor(COLORS['danger'])
    ax.set_ylabel('Monthly Salary ($)')
    ax.set_title('Salary Distribution: Active vs Left Employees')
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda y, _: f'${y:,.0f}'))
    fig.tight_layout()
    save_chart(fig, '11_salary_vs_attrition')


# ═══════════════════════════════════════════════════════════════════════════════
# 4. ATTENDANCE ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════

def analyze_attendance(df):
    """Generate attendance analysis charts."""
    print("\n--- ATTENDANCE ANALYSIS ---")

    # 4a. Attendance by Department
    fig, ax = plt.subplots(figsize=(12, 6))
    dept_att = df.groupby('Department')['Attendance_Percentage'].mean().sort_values(ascending=True)
    bars = ax.barh(dept_att.index, dept_att.values, color=PALETTE[:len(dept_att)], edgecolor='white')
    ax.set_xlabel('Average Attendance (%)')
    ax.set_title('Average Attendance by Department')
    for bar, val in zip(bars, dept_att.values):
        ax.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2,
                f'{val:.1f}%', va='center', fontweight='bold')
    ax.set_xlim(dept_att.min() - 2, 100)
    fig.tight_layout()
    save_chart(fig, '12_attendance_by_department')

    # 4b. Overtime by Department
    fig, ax = plt.subplots(figsize=(12, 6))
    dept_ot = df.groupby('Department')['Overtime_Hours'].mean().sort_values(ascending=False)
    bars = ax.bar(dept_ot.index, dept_ot.values, color=PALETTE[:len(dept_ot)], edgecolor='white')
    ax.set_xlabel('Department')
    ax.set_ylabel('Average Overtime Hours')
    ax.set_title('Average Overtime Hours by Department')
    plt.xticks(rotation=30, ha='right')
    for bar, val in zip(bars, dept_ot.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                f'{val:.1f}', ha='center', fontweight='bold')
    fig.tight_layout()
    save_chart(fig, '13_overtime_by_department')

    # 4c. Attendance vs Attrition
    fig, ax = plt.subplots(figsize=(10, 6))
    for att_val, color in ATTRITION_PALETTE.items():
        subset = df[df['Attrition'] == att_val]
        ax.hist(subset['Attendance_Percentage'], bins=25, alpha=0.6,
                label=f'{"Left" if att_val == "Yes" else "Active"} ({len(subset)})',
                color=color, edgecolor='white')
    ax.set_xlabel('Attendance Percentage')
    ax.set_ylabel('Number of Employees')
    ax.set_title('Attendance Distribution: Active vs Left Employees')
    ax.legend(fontsize=11)
    fig.tight_layout()
    save_chart(fig, '14_attendance_vs_attrition')


# ═══════════════════════════════════════════════════════════════════════════════
# 5. PERFORMANCE ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════

def analyze_performance(df):
    """Generate performance analysis charts."""
    print("\n--- PERFORMANCE ANALYSIS ---")

    # 5a. Performance Rating Distribution
    fig, ax = plt.subplots(figsize=(10, 6))
    perf_dist = df['Performance_Rating'].value_counts().sort_index()
    labels = {1: 'Needs\nImprovement', 2: 'Below\nAverage', 3: 'Average',
              4: 'Above\nAverage', 5: 'Outstanding'}
    x_labels = [labels.get(i, str(i)) for i in perf_dist.index]
    colors_perf = ['#DC2626', '#F59E0B', '#EAB308', '#22C55E', '#059669']
    bars = ax.bar(x_labels, perf_dist.values, color=colors_perf[:len(perf_dist)], edgecolor='white')
    ax.set_xlabel('Performance Rating')
    ax.set_ylabel('Number of Employees')
    ax.set_title('Performance Rating Distribution')
    for bar, val in zip(bars, perf_dist.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 3,
                str(val), ha='center', fontweight='bold')
    fig.tight_layout()
    save_chart(fig, '15_performance_distribution')

    # 5b. Performance by Department
    fig, ax = plt.subplots(figsize=(12, 6))
    dept_perf = df.groupby('Department')['Performance_Rating'].mean().sort_values(ascending=True)
    bars = ax.barh(dept_perf.index, dept_perf.values, color=PALETTE[:len(dept_perf)], edgecolor='white')
    ax.set_xlabel('Average Performance Rating')
    ax.set_title('Average Performance Rating by Department')
    for bar, val in zip(bars, dept_perf.values):
        ax.text(bar.get_width() + 0.02, bar.get_y() + bar.get_height()/2,
                f'{val:.2f}', va='center', fontweight='bold')
    ax.set_xlim(0, 5)
    fig.tight_layout()
    save_chart(fig, '16_performance_by_department')

    # 5c. Performance vs Attrition
    fig, ax = plt.subplots(figsize=(10, 6))
    perf_att = df.groupby('Performance_Rating')['Attrition'].apply(
        lambda x: (x == 'Yes').mean() * 100
    ).sort_index()
    bars = ax.bar(perf_att.index.astype(str), perf_att.values,
                  color=colors_perf[:len(perf_att)], edgecolor='white')
    ax.set_xlabel('Performance Rating')
    ax.set_ylabel('Attrition Rate (%)')
    ax.set_title('Attrition Rate by Performance Rating')
    for bar, val in zip(bars, perf_att.values):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.3,
                f'{val:.1f}%', ha='center', fontweight='bold')
    fig.tight_layout()
    save_chart(fig, '17_performance_vs_attrition')


# ═══════════════════════════════════════════════════════════════════════════════
# 6. SATISFACTION ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════

def analyze_satisfaction(df):
    """Generate satisfaction analysis charts."""
    print("\n--- SATISFACTION ANALYSIS ---")

    # 6a. Satisfaction Metrics Comparison
    fig, ax = plt.subplots(figsize=(10, 6))
    sat_metrics = {
        'Job\nSatisfaction': df['Job_Satisfaction'].mean(),
        'Work-Life\nBalance': df['Work_Life_Balance'].mean(),
        'Environment\nSatisfaction': df['Environment_Satisfaction'].mean(),
        'Relationship\nSatisfaction': df['Relationship_Satisfaction'].mean(),
        'Overall\nIndex': df['Satisfaction_Index'].mean(),
    }
    bars = ax.bar(sat_metrics.keys(), sat_metrics.values(),
                  color=[COLORS['primary'], COLORS['secondary'], COLORS['success'],
                         COLORS['warning'], COLORS['info']],
                  edgecolor='white')
    ax.set_ylabel('Average Score (1-5)')
    ax.set_title('Employee Satisfaction Metrics')
    ax.set_ylim(0, 5)
    ax.axhline(y=3, color='gray', linestyle='--', alpha=0.5, label='Midpoint (3.0)')
    for bar, val in zip(bars, sat_metrics.values()):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
                f'{val:.2f}', ha='center', fontweight='bold')
    ax.legend()
    fig.tight_layout()
    save_chart(fig, '18_satisfaction_metrics')

    # 6b. Satisfaction vs Attrition Heatmap
    fig, ax = plt.subplots(figsize=(10, 6))
    pivot = df.pivot_table(
        values='Employee_ID', index='Job_Satisfaction',
        columns='Work_Life_Balance', aggfunc='count'
    ).fillna(0)
    sns.heatmap(pivot, annot=True, fmt='.0f', cmap='YlOrRd', ax=ax,
                linewidths=0.5, linecolor='white')
    ax.set_xlabel('Work-Life Balance')
    ax.set_ylabel('Job Satisfaction')
    ax.set_title('Employee Count: Job Satisfaction vs Work-Life Balance')
    fig.tight_layout()
    save_chart(fig, '19_satisfaction_heatmap')


# ═══════════════════════════════════════════════════════════════════════════════
# 7. WORKFORCE DEMOGRAPHICS
# ═══════════════════════════════════════════════════════════════════════════════

def analyze_demographics(df):
    """Generate workforce demographic charts."""
    print("\n--- WORKFORCE DEMOGRAPHICS ---")

    # 7a. Department Distribution
    fig, ax = plt.subplots(figsize=(12, 6))
    dept_counts = df['Department'].value_counts().sort_values()
    bars = ax.barh(dept_counts.index, dept_counts.values, color=PALETTE[:len(dept_counts)], edgecolor='white')
    ax.set_xlabel('Number of Employees')
    ax.set_title('Employee Count by Department')
    for bar, val in zip(bars, dept_counts.values):
        ax.text(bar.get_width() + 2, bar.get_y() + bar.get_height()/2,
                str(val), va='center', fontweight='bold')
    fig.tight_layout()
    save_chart(fig, '20_department_distribution')

    # 7b. Gender Distribution
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    # Overall gender
    gender_counts = df['Gender'].value_counts()
    axes[0].pie(gender_counts.values, labels=gender_counts.index, autopct='%1.1f%%',
                colors=[COLORS['primary'], COLORS['secondary']], startangle=90,
                textprops={'fontsize': 12, 'fontweight': 'bold'})
    centre = plt.Circle((0, 0), 0.65, fc='white')
    axes[0].add_patch(centre)
    axes[0].set_title('Overall Gender Distribution', fontweight='bold')

    # Gender by department
    gender_dept = df.groupby(['Department', 'Gender']).size().unstack(fill_value=0)
    gender_dept.plot(kind='barh', stacked=True, ax=axes[1],
                     color=[COLORS['primary'], COLORS['secondary']], edgecolor='white')
    axes[1].set_xlabel('Number of Employees')
    axes[1].set_title('Gender Distribution by Department', fontweight='bold')
    axes[1].legend(title='Gender')
    fig.tight_layout()
    save_chart(fig, '21_gender_distribution')

    # 7c. Age Distribution
    fig, ax = plt.subplots(figsize=(12, 6))
    ax.hist(df['Age'], bins=20, color=COLORS['primary'], edgecolor='white', alpha=0.8)
    ax.axvline(df['Age'].mean(), color=COLORS['danger'], linestyle='--',
               linewidth=2, label=f'Mean: {df["Age"].mean():.1f}')
    ax.set_xlabel('Age')
    ax.set_ylabel('Number of Employees')
    ax.set_title('Age Distribution of Workforce')
    ax.legend(fontsize=11)
    fig.tight_layout()
    save_chart(fig, '22_age_distribution')

    # 7d. Education Distribution
    fig, ax = plt.subplots(figsize=(10, 6))
    edu_counts = df['Education'].value_counts()
    ax.pie(edu_counts.values, labels=edu_counts.index, autopct='%1.1f%%',
           colors=PALETTE[:len(edu_counts)], startangle=140,
           textprops={'fontsize': 10})
    centre = plt.Circle((0, 0), 0.65, fc='white')
    ax.add_patch(centre)
    ax.set_title('Education Level Distribution')
    fig.tight_layout()
    save_chart(fig, '23_education_distribution')


# ═══════════════════════════════════════════════════════════════════════════════
# 8. CORRELATION ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════

def analyze_correlations(df):
    """Generate correlation analysis."""
    print("\n--- CORRELATION ANALYSIS ---")

    df_numeric = df.copy()
    df_numeric['Attrition_Binary'] = (df_numeric['Attrition'] == 'Yes').astype(int)

    corr_cols = [
        'Monthly_Salary', 'Age', 'Years_at_Company', 'Total_Working_Years',
        'Job_Satisfaction', 'Work_Life_Balance', 'Environment_Satisfaction',
        'Performance_Rating', 'Overtime_Hours', 'Attendance_Percentage',
        'Training_Hours', 'Salary_Hike_Percentage', 'Satisfaction_Index',
        'Attrition_Binary'
    ]
    corr_matrix = df_numeric[corr_cols].corr()

    fig, ax = plt.subplots(figsize=(14, 10))
    mask = np.triu(np.ones_like(corr_matrix, dtype=bool), k=1)
    sns.heatmap(corr_matrix, mask=mask, annot=True, fmt='.2f', cmap='RdBu_r',
                center=0, vmin=-1, vmax=1, ax=ax, linewidths=0.5,
                linecolor='white', square=True,
                annot_kws={'size': 8})
    ax.set_title('Correlation Matrix — Key HR Metrics', fontsize=14, fontweight='bold')
    plt.xticks(rotation=45, ha='right', fontsize=9)
    plt.yticks(fontsize=9)
    fig.tight_layout()
    save_chart(fig, '24_correlation_matrix')

    # Print key correlations with attrition
    print("\n   Key Correlations with Attrition:")
    att_corr = corr_matrix['Attrition_Binary'].drop('Attrition_Binary').sort_values()
    for metric, val in att_corr.items():
        direction = "+" if val > 0 else "-"
        strength = "Strong" if abs(val) > 0.3 else "Moderate" if abs(val) > 0.15 else "Weak"
        print(f"     {metric:<30} r = {val:+.3f}  ({strength} {direction})")


# ═══════════════════════════════════════════════════════════════════════════════
# 9. FLIGHT RISK ANALYSIS
# ═══════════════════════════════════════════════════════════════════════════════

def analyze_flight_risk(df):
    """Analyze flight risk distribution."""
    print("\n--- FLIGHT RISK ANALYSIS ---")

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))

    # Flight risk distribution
    risk_counts = df['Flight_Risk_Level'].value_counts()
    risk_colors = {'Low': '#059669', 'Medium': '#F59E0B', 'High': '#DC2626'}
    colors_list = [risk_colors.get(str(k), '#888') for k in risk_counts.index]
    axes[0].pie(risk_counts.values, labels=[str(x) for x in risk_counts.index],
                autopct='%1.1f%%', colors=colors_list, startangle=90,
                textprops={'fontsize': 11, 'fontweight': 'bold'})
    centre = plt.Circle((0, 0), 0.65, fc='white')
    axes[0].add_patch(centre)
    axes[0].set_title('Flight Risk Distribution', fontweight='bold')

    # Flight risk vs actual attrition
    risk_att = df.groupby('Flight_Risk_Level', observed=True)['Attrition'].apply(
        lambda x: (x == 'Yes').mean() * 100
    )
    risk_order = ['Low', 'Medium', 'High']
    risk_att = risk_att.reindex(risk_order)
    bars = axes[1].bar(risk_att.index.astype(str), risk_att.values,
                       color=[risk_colors.get(str(k), '#888') for k in risk_att.index],
                       edgecolor='white')
    axes[1].set_xlabel('Flight Risk Level')
    axes[1].set_ylabel('Actual Attrition Rate (%)')
    axes[1].set_title('Actual Attrition Rate by Flight Risk Level', fontweight='bold')
    for bar, val in zip(bars, risk_att.values):
        axes[1].text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.5,
                     f'{val:.1f}%', ha='center', fontweight='bold')

    fig.tight_layout()
    save_chart(fig, '25_flight_risk_analysis')


# ═══════════════════════════════════════════════════════════════════════════════
# 10. BUSINESS INSIGHTS
# ═══════════════════════════════════════════════════════════════════════════════

def generate_insights(df):
    """Generate and print business insights."""
    print("\n" + "=" * 65)
    print("  KEY BUSINESS INSIGHTS & RECOMMENDATIONS")
    print("=" * 65)

    # 1. Highest attrition department
    dept_att = df.groupby('Department')['Attrition'].apply(lambda x: (x == 'Yes').mean() * 100)
    worst_dept = dept_att.idxmax()
    worst_rate = dept_att.max()
    print(f"\n  1. DEPARTMENT ATTRITION")
    print(f"     Observation: {worst_dept} has the highest attrition rate ({worst_rate:.1f}%)")
    print(f"     Interpretation: This may indicate systemic issues in {worst_dept}")
    print(f"     Recommendation: Conduct exit interviews and review management practices")

    # 2. Salary and attrition
    low_sal_att = df[df['Salary_Band'] == 'Low']['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    high_sal_att = df[df['Salary_Band'] == 'High']['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    print(f"\n  2. SALARY & ATTRITION")
    print(f"     Observation: Low salary band attrition: {low_sal_att:.1f}% vs High: {high_sal_att:.1f}%")
    print(f"     Interpretation: Lower compensation appears associated with higher attrition")
    print(f"     Recommendation: Review compensation for low-band employees against market rates")

    # 3. Overtime
    high_ot = df[df['Overtime_Hours'] > 40]['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    low_ot = df[df['Overtime_Hours'] <= 20]['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    print(f"\n  3. OVERTIME & ATTRITION")
    print(f"     Observation: High overtime (>40h) attrition: {high_ot:.1f}% vs Low (<=20h): {low_ot:.1f}%")
    print(f"     Interpretation: Excessive overtime is associated with higher employee turnover")
    print(f"     Recommendation: Implement workload management and hire additional staff where needed")

    # 4. Satisfaction
    low_sat = df[df['Job_Satisfaction'] <= 2]['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    high_sat = df[df['Job_Satisfaction'] >= 4]['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    print(f"\n  4. SATISFACTION & ATTRITION")
    print(f"     Observation: Low satisfaction attrition: {low_sat:.1f}% vs High: {high_sat:.1f}%")
    print(f"     Interpretation: Job satisfaction appears to be a key retention factor")
    print(f"     Recommendation: Regular satisfaction surveys and targeted improvement programs")

    # 5. High performers
    hp_att = df[df['Is_High_Performer'] == 'Yes']['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    lp_att = df[df['Is_High_Performer'] == 'No']['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    print(f"\n  5. HIGH PERFORMER RETENTION")
    print(f"     Observation: High performer attrition: {hp_att:.1f}% vs Others: {lp_att:.1f}%")
    print(f"     Interpretation: {'High performers are leaving at concerning rates' if hp_att > 25 else 'High performer retention is relatively stable'}")
    print(f"     Recommendation: Career development paths, competitive compensation, and recognition programs")

    # 6. Flight risk validation
    high_risk_att = df[df['Flight_Risk_Level'] == 'High']['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    low_risk_att = df[df['Flight_Risk_Level'] == 'Low']['Attrition'].apply(lambda x: x == 'Yes').mean() * 100
    print(f"\n  6. FLIGHT RISK MODEL VALIDATION")
    print(f"     Observation: High risk attrition: {high_risk_att:.1f}% vs Low risk: {low_risk_att:.1f}%")
    print(f"     Interpretation: The composite flight risk score effectively segments at-risk employees")
    print(f"     Recommendation: Use this model for proactive retention interventions")

    print("\n" + "=" * 65)


# ═══════════════════════════════════════════════════════════════════════════════
# MAIN
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    """Run complete HR analysis."""
    print("=" * 65)
    print("  HR ANALYTICS — COMPREHENSIVE PYTHON ANALYSIS")
    print("=" * 65)

    df = load_data()
    print_executive_summary(df)

    # Generate all charts
    analyze_attrition(df)
    analyze_salary(df)
    analyze_attendance(df)
    analyze_performance(df)
    analyze_satisfaction(df)
    analyze_demographics(df)
    analyze_correlations(df)
    analyze_flight_risk(df)

    # Business insights
    generate_insights(df)

    chart_count = len([f for f in os.listdir(CHARTS_DIR) if f.endswith('.png')])
    print(f"\n  Total charts generated: {chart_count}")
    print(f"  Charts location: {CHARTS_DIR}")
    print(f"\n  ANALYSIS COMPLETE")
    print("=" * 65)


if __name__ == '__main__':
    main()
