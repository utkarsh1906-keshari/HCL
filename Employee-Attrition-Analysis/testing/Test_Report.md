# Test Report — Employee Attrition Analysis (Project 10)

**Dataset:** IBM HR Analytics Employee Attrition (`1,470` authentic rows)  
**Note:** All edge-case perturbations were executed on isolated in-memory copies so `data/raw/` remains completely untouched.

## Summary Table

| Test ID | Test Case | Input Condition | Expected Result | Actual Result | Status |
|---|---|---|---|---|---|
| TC-01 | Missing Tenure Values | Inject 5 missing (NaN) values into YearsAtCompany on an isolated copy of the 1,470-row dataset. | Missing tenure count = 5; rows labeled TenureGroup = 'Unknown' (not silently dropped); Total = 1,470; Overall Attrition Rate stays 16.12%. | missing_tenure_values = 5; TenureGroup='Unknown' count = 5; Total = 1470; Attrition Rate = 16.12%. | **PASS** |
| TC-02 | Salary Outliers | Run IQR outlier detection (Upper Fence = Q3 + 1.5*IQR) on MonthlyIncome across the authentic 1,470 rows. | Upper Fence = 16,581.00; 114 high-salary rows flagged (SalaryOutlierFlag='Yes'); all 114 belong to senior JobLevel >= 4 and are retained without deletion. | Upper Fence = 16,581.00; Flagged count = 114; Min JobLevel among outliers = 4; Max MonthlyIncome = 19,999.00; Rows retained = 1470. | **PASS** |
| TC-03 | Single-Employee Departments | Add two isolated 1-employee test departments: Legal (Attrition='No') and Audit (Attrition='Yes') without modifying raw data. | Legal (1 emp, 0 left) -> 0.00% attrition; Audit (1 emp, 1 left) -> 100.00% attrition; no division-by-zero or aggregation errors. | Legal (1 emp, 0 left) = 0.00%; Audit (1 emp, 1 left) = 100.00%. | **PASS** |

## Detailed Explanations for Beginners

1. **TC-01 (Missing Tenure Values):** The authentic IBM HR dataset has `0` missing values. To prove our pipeline handles missing tenure safely, we injected `5` missing `YearsAtCompany` values into a test copy. Our cleaning function labeled them `'Unknown'` rather than dropping the employees, preserving exact total headcount (`1,470`) and overall attrition rate (`16.12%`).
2. **TC-02 (Salary Outliers):** Using the Interquartile Range (IQR) method, `Q1 = 2,911`, `Q3 = 8,379`, and the upper fence `Q3 + 1.5 * IQR = 16,581`. Exactly `114` employees earn above `16,581` (up to `19,999`). Inspecting their `JobLevel` reveals all `114` are senior employees (`JobLevel >= 4` — Managers and Directors). Therefore, these are genuine executive salaries, **not** data errors, and are retained and flagged (`SalaryOutlierFlag = 'Yes'`).
3. **TC-03 (Single-Employee Departments):** In the authentic dataset, the smallest department (`Human Resources`) has `63` employees. To verify single-employee department edge cases, we tested two 1-employee departments (`0` left and `1` left). Both calculated cleanly as `0.00%` and `100.00%` without errors, and our Oracle SQL queries use `NULLIF(COUNT(...), 0)` and Power BI uses `DIVIDE(..., 0)` to guard against division by zero.