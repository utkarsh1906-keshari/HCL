"""
Employee Attrition Analysis - Data Cleaning Script
--------------------------------------------------
Reads the untouched raw IBM HR Analytics Employee Attrition dataset from
data/raw/WA_Fn-UseC_-HR-Employee-Attrition.csv, performs quality checks,
handles missing/invalid values safely, derives standardized Tenure Group
and Salary Band columns, flags statistical salary outliers (without deleting
genuine records), and exports the cleaned dataset to data/cleaned/.
"""

from pathlib import Path
import pandas as pd


BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_PATH = BASE_DIR / "data" / "raw" / "WA_Fn-UseC_-HR-Employee-Attrition.csv"
CLEANED_DATA_PATH = BASE_DIR / "data" / "cleaned" / "hr_employee_attrition_cleaned.csv"


def assign_tenure_group(years: float) -> str:
    """Assign a consistent tenure bucket from YearsAtCompany."""
    if pd.isna(years):
        return "Unknown"
    if years <= 2:
        return "0-2 Years"
    if years <= 5:
        return "3-5 Years"
    if years <= 10:
        return "6-10 Years"
    return "11+ Years"


def assign_salary_band(monthly_income: float) -> str:
    """Assign a consistent monthly salary band from MonthlyIncome."""
    if pd.isna(monthly_income):
        return "Unknown"
    if monthly_income < 3000:
        return "Low (<3,000)"
    if monthly_income < 6000:
        return "Mid (3,000-5,999)"
    if monthly_income < 10000:
        return "High (6,000-9,999)"
    return "Executive (10,000+)"


def clean_hr_dataset(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Clean the IBM HR Attrition DataFrame and return (cleaned_df, quality_summary).

    Rules applied:
    1. Keep original raw file untouched; work on a copy.
    2. Strip leading/trailing whitespace in string columns.
    3. Remove exact duplicate rows and duplicate EmployeeNumber records if present.
    4. Validate Attrition values ('Yes' / 'No') and exclude invalid/missing Attrition
       rows from rate calculations if any exist.
    5. Handle missing YearsAtCompany safely by flagging as 'Unknown' (or imputing
       median only in sensitivity checks; never silently fabricate values).
    6. Drop zero-variance constant columns (EmployeeCount, Over18, StandardHours).
    7. Flag IQR-based MonthlyIncome outliers (> Q3 + 1.5 * IQR) while retaining
       genuine executive salaries.
    8. Add standardized TenureGroup, SalaryBand, and numeric AttritionFlag columns.
    """
    cleaned = df.copy()
    initial_rows, initial_cols = cleaned.shape

    text_cols = cleaned.select_dtypes(include=["object", "string"]).columns
    for col in text_cols:
        cleaned[col] = cleaned[col].astype("string").str.strip()

    exact_duplicates = int(cleaned.duplicated().sum())
    if exact_duplicates > 0:
        cleaned = cleaned.drop_duplicates().reset_index(drop=True)

    duplicate_emp_ids = int(cleaned["EmployeeNumber"].duplicated().sum())
    if duplicate_emp_ids > 0:
        cleaned = cleaned.drop_duplicates(subset=["EmployeeNumber"], keep="first").reset_index(drop=True)

    valid_attrition = cleaned["Attrition"].isin(["Yes", "No"])
    invalid_attrition_count = int((~valid_attrition).sum())
    if invalid_attrition_count > 0:
        cleaned = cleaned[valid_attrition].reset_index(drop=True)

    # Capture missing counts before derived columns are added
    missing_before = int(cleaned.isna().sum().sum())
    missing_tenure = int(cleaned["YearsAtCompany"].isna().sum())

    constant_cols = [col for col in cleaned.columns if cleaned[col].nunique(dropna=False) <= 1]
    cleaned = cleaned.drop(columns=constant_cols)

    # Binary target flag (1 = Left, 0 = Retained)
    cleaned["AttritionFlag"] = (cleaned["Attrition"] == "Yes").astype(int)

    cleaned["TenureGroup"] = cleaned["YearsAtCompany"].apply(assign_tenure_group)
    tenure_order = {
        "0-2 Years": 1,
        "3-5 Years": 2,
        "6-10 Years": 3,
        "11+ Years": 4,
        "Unknown": 5,
    }
    cleaned["TenureSortOrder"] = cleaned["TenureGroup"].map(tenure_order)

    cleaned["SalaryBand"] = cleaned["MonthlyIncome"].apply(assign_salary_band)
    salary_order = {
        "Low (<3,000)": 1,
        "Mid (3,000-5,999)": 2,
        "High (6,000-9,999)": 3,
        "Executive (10,000+)": 4,
        "Unknown": 5,
    }
    cleaned["SalaryBandSortOrder"] = cleaned["SalaryBand"].map(salary_order)

    # Detect statistical salary outliers using IQR (retain genuine records, flag them)
    q1 = float(cleaned["MonthlyIncome"].quantile(0.25))
    q3 = float(cleaned["MonthlyIncome"].quantile(0.75))
    iqr = q3 - q1
    lower_fence = max(0.0, q1 - 1.5 * iqr)
    upper_fence = q3 + 1.5 * iqr
    is_outlier = (cleaned["MonthlyIncome"] < lower_fence) | (cleaned["MonthlyIncome"] > upper_fence)
    cleaned["SalaryOutlierFlag"] = is_outlier.map({True: "Yes", False: "No"})

    quality_summary = {
        "initial_rows": initial_rows,
        "initial_columns": initial_cols,
        "final_rows": int(cleaned.shape[0]),
        "final_columns": int(cleaned.shape[1]),
        "exact_duplicates_removed": exact_duplicates,
        "duplicate_employee_ids_removed": duplicate_emp_ids,
        "invalid_attrition_removed": invalid_attrition_count,
        "missing_values_total": missing_before,
        "missing_tenure_values": missing_tenure,
        "constant_columns_dropped": constant_cols,
        "salary_q1": q1,
        "salary_q3": q3,
        "salary_iqr": iqr,
        "salary_upper_fence": upper_fence,
        "salary_outliers_flagged": int(is_outlier.sum()),
    }
    return cleaned, quality_summary


def main() -> None:
    if not RAW_DATA_PATH.exists():
        raise FileNotFoundError(f"Raw dataset not found at: {RAW_DATA_PATH}")

    raw_df = pd.read_csv(RAW_DATA_PATH)
    cleaned_df, summary = clean_hr_dataset(raw_df)

    CLEANED_DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    cleaned_df.to_csv(CLEANED_DATA_PATH, index=False)

    total_emp = len(cleaned_df)
    left_emp = int(cleaned_df["AttritionFlag"].sum())
    retained_emp = total_emp - left_emp
    attrition_rate = (left_emp / total_emp) * 100 if total_emp > 0 else 0.0

    print("=== DATA CLEANING SUMMARY ===")
    for k, v in summary.items():
        print(f"{k}: {v}")
    print("\n=== FINAL VALIDATION METRICS ===")
    print(f"Total Employees    : {total_emp}")
    print(f"Employees Who Left : {left_emp}")
    print(f"Employees Retained : {retained_emp}")
    print(f"Attrition Rate (%) : {attrition_rate:.2f}%")
    print(f"Saved cleaned CSV  : {CLEANED_DATA_PATH}")


if __name__ == "__main__":
    main()
