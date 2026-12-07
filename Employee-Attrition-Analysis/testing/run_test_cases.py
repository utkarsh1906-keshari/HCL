"""
Mandatory Test Cases Runner for Employee Attrition Analysis (Project 10)
------------------------------------------------------------------------
Tests the 3 mandatory edge cases on isolated in-memory copies of the
authentic IBM HR dataset (never modifying data/raw/):
  Test Case 1: Missing Tenure Values (YearsAtCompany is NaN)
  Test Case 2: Salary Outliers (MonthlyIncome > Upper IQR Fence)
  Test Case 3: Single-Employee Departments (n = 1 department edge cases)
"""

from pathlib import Path
import sys
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
sys.path.append(str(BASE_DIR / "python"))
from data_cleaning import clean_hr_dataset

RAW_CSV = BASE_DIR / "data" / "raw" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
REPORT_PATH = BASE_DIR / "testing" / "Test_Report.md"


def calc_attrition_rate(df: pd.DataFrame) -> float:
    total = len(df)
    left = int(df["AttritionFlag"].sum())
    return round((left / total) * 100, 2) if total > 0 else 0.0


def main() -> None:
    raw_df = pd.read_csv(RAW_CSV)
    results = []

    # TC-01: Missing Tenure Values (isolated copy)
    tc1_df = raw_df.copy()
    tc1_df.loc[tc1_df.index[:5], "YearsAtCompany"] = None
    tc1_clean, tc1_summary = clean_hr_dataset(tc1_df)
    tc1_unknown_count = int((tc1_clean["TenureGroup"] == "Unknown").sum())
    tc1_total_rate = calc_attrition_rate(tc1_clean)
    tc1_pass = (
        tc1_summary["missing_tenure_values"] == 5
        and tc1_unknown_count == 5
        and len(tc1_clean) == 1470
        and tc1_total_rate == 16.12
    )
    results.append({
        "id": "TC-01",
        "name": "Missing Tenure Values",
        "condition": "Inject 5 missing (NaN) values into YearsAtCompany on an isolated copy of the 1,470-row dataset.",
        "expected": "Missing tenure count = 5; rows labeled TenureGroup = 'Unknown' (not silently dropped); Total = 1,470; Overall Attrition Rate stays 16.12%.",
        "actual": f"missing_tenure_values = {tc1_summary['missing_tenure_values']}; TenureGroup='Unknown' count = {tc1_unknown_count}; Total = {len(tc1_clean)}; Attrition Rate = {tc1_total_rate:.2f}%.",
        "status": "PASS" if tc1_pass else "FAIL",
    })

    # TC-02: Salary Outliers
    tc2_clean, tc2_summary = clean_hr_dataset(raw_df)
    outliers_df = tc2_clean[tc2_clean["SalaryOutlierFlag"] == "Yes"]
    min_job_level = int(outliers_df["JobLevel"].min())
    max_income = float(outliers_df["MonthlyIncome"].max())
    tc2_pass = (
        tc2_summary["salary_upper_fence"] == 16581.0
        and tc2_summary["salary_outliers_flagged"] == 114
        and len(tc2_clean) == 1470
        and min_job_level >= 4
    )
    results.append({
        "id": "TC-02",
        "name": "Salary Outliers",
        "condition": "Run IQR outlier detection (Upper Fence = Q3 + 1.5*IQR) on MonthlyIncome across the authentic 1,470 rows.",
        "expected": "Upper Fence = 16,581.00; 114 high-salary rows flagged (SalaryOutlierFlag='Yes'); all 114 belong to senior JobLevel >= 4 and are retained without deletion.",
        "actual": f"Upper Fence = {tc2_summary['salary_upper_fence']:,.2f}; Flagged count = {tc2_summary['salary_outliers_flagged']}; Min JobLevel among outliers = {min_job_level}; Max MonthlyIncome = {max_income:,.2f}; Rows retained = {len(tc2_clean)}.",
        "status": "PASS" if tc2_pass else "FAIL",
    })

    # TC-03: Single-Employee Departments (isolated copy)
    tc3_df = raw_df.copy()
    sample_row_no = tc3_df[tc3_df["Attrition"] == "No"].iloc[0].copy()
    sample_row_no["EmployeeNumber"] = 999001
    sample_row_no["Department"] = "Legal (Test 1-Emp Retained)"

    sample_row_yes = tc3_df[tc3_df["Attrition"] == "Yes"].iloc[0].copy()
    sample_row_yes["EmployeeNumber"] = 999002
    sample_row_yes["Department"] = "Audit (Test 1-Emp Left)"

    tc3_df = pd.concat([tc3_df, pd.DataFrame([sample_row_no, sample_row_yes])], ignore_index=True)
    tc3_clean, _ = clean_hr_dataset(tc3_df)
    dept_rates = (
        tc3_clean.groupby("Department")
        .agg(Total=("EmployeeNumber", "count"), Left=("AttritionFlag", "sum"))
        .assign(Rate=lambda x: (x["Left"] / x["Total"] * 100).round(2))
    )
    legal_rate = float(dept_rates.loc["Legal (Test 1-Emp Retained)", "Rate"])
    audit_rate = float(dept_rates.loc["Audit (Test 1-Emp Left)", "Rate"])
    tc3_pass = (legal_rate == 0.0) and (audit_rate == 100.0)
    results.append({
        "id": "TC-03",
        "name": "Single-Employee Departments",
        "condition": "Add two isolated 1-employee test departments: Legal (Attrition='No') and Audit (Attrition='Yes') without modifying raw data.",
        "expected": "Legal (1 emp, 0 left) -> 0.00% attrition; Audit (1 emp, 1 left) -> 100.00% attrition; no division-by-zero or aggregation errors.",
        "actual": f"Legal (1 emp, 0 left) = {legal_rate:.2f}%; Audit (1 emp, 1 left) = {audit_rate:.2f}%.",
        "status": "PASS" if tc3_pass else "FAIL",
    })

    md_lines = [
        "# Test Report — Employee Attrition Analysis (Project 10)",
        "",
        "**Dataset:** IBM HR Analytics Employee Attrition (`1,470` authentic rows)  ",
        "**Note:** All edge-case perturbations were executed on isolated in-memory copies so `data/raw/` remains completely untouched.",
        "",
        "## Summary Table",
        "",
        "| Test ID | Test Case | Input Condition | Expected Result | Actual Result | Status |",
        "|---|---|---|---|---|---|",
    ]
    for r in results:
        md_lines.append(
            f"| {r['id']} | {r['name']} | {r['condition']} | {r['expected']} | {r['actual']} | **{r['status']}** |"
        )

    md_lines.extend([
        "",
        "## Detailed Explanations for Beginners",
        "",
        "1. **TC-01 (Missing Tenure Values):** The authentic IBM HR dataset has `0` missing values. To prove our pipeline handles missing tenure safely, we injected `5` missing `YearsAtCompany` values into a test copy. Our cleaning function labeled them `'Unknown'` rather than dropping the employees, preserving exact total headcount (`1,470`) and overall attrition rate (`16.12%`).",
        "2. **TC-02 (Salary Outliers):** Using the Interquartile Range (IQR) method, `Q1 = 2,911`, `Q3 = 8,379`, and the upper fence `Q3 + 1.5 * IQR = 16,581`. Exactly `114` employees earn above `16,581` (up to `19,999`). Inspecting their `JobLevel` reveals all `114` are senior employees (`JobLevel >= 4` — Managers and Directors). Therefore, these are genuine executive salaries, **not** data errors, and are retained and flagged (`SalaryOutlierFlag = 'Yes'`).",
        "3. **TC-03 (Single-Employee Departments):** In the authentic dataset, the smallest department (`Human Resources`) has `63` employees. To verify single-employee department edge cases, we tested two 1-employee departments (`0` left and `1` left). Both calculated cleanly as `0.00%` and `100.00%` without errors, and our Oracle SQL queries use `NULLIF(COUNT(...), 0)` and Power BI uses `DIVIDE(..., 0)` to guard against division by zero.",
    ])

    REPORT_PATH.write_text("\n".join(md_lines), encoding="utf-8")
    for r in results:
        print(f"[{r['status']}] {r['id']} - {r['name']}: {r['actual']}")
    print("Saved Test Report to:", REPORT_PATH)


if __name__ == "__main__":
    main()
