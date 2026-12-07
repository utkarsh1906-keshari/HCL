# Calculation Verification Report — Employee Attrition Analysis

**Consistent KPI Formula Across Python, Oracle SQL, and Power BI:**

`Attrition Rate (%) = (Employees Who Left / Total Employees) × 100`

## 1. Overall Verification (Manual vs Python Cleaned vs SQL/DAX Definition)

| Metric | Manual Raw CSV | Python Cleaned CSV | Oracle SQL / Power BI Status |
|---|---|---|---|
| Total Employees | 1470 | 1470 | Matches (`COUNT` / `COUNTROWS`) |
| Employees Who Left | 237 | 237 | Matches (`SUM(ATTRITION_FLAG)`) |
| Employees Retained | 1233 | 1233 | Matches (`Total - Left`) |
| Overall Attrition Rate (%) | 16.12% | 16.12% | Exact match (`237 / 1470 × 100 = 16.12%`) |

## 2. Department-wise Attrition Verification

| Department | Total_Employees | Employees_Left | Employees_Retained | Attrition_Rate_Pct |
| --- | --- | --- | --- | --- |
| Sales | 446 | 92 | 354 | 20.63 |
| Human Resources | 63 | 12 | 51 | 19.05 |
| Research & Development | 961 | 133 | 828 | 13.84 |

## 3. Tenure-wise Attrition Verification

Boundary definitions: `0-2 Years` (`<=2`), `3-5 Years` (`3..5`), `6-10 Years` (`6..10`), `11+ Years` (`>=11`).

| TenureGroup | Total_Employees | Employees_Left | Employees_Retained | Attrition_Rate_Pct |
| --- | --- | --- | --- | --- |
| 0-2 Years | 342 | 102 | 240 | 29.82 |
| 3-5 Years | 434 | 60 | 374 | 13.82 |
| 6-10 Years | 448 | 55 | 393 | 12.28 |
| 11+ Years | 246 | 20 | 226 | 8.13 |

## 4. Salary-Band-wise Attrition Verification

Boundary definitions: `Low (<3,000)`, `Mid (3,000-5,999)`, `High (6,000-9,999)`, `Executive (10,000+)`.

| SalaryBand | Total_Employees | Employees_Left | Employees_Retained | Attrition_Rate_Pct |
| --- | --- | --- | --- | --- |
| Low (<3,000) | 395 | 113 | 282 | 28.61 |
| Mid (3,000-5,999) | 519 | 66 | 453 | 12.72 |
| High (6,000-9,999) | 275 | 33 | 242 | 12.00 |
| Executive (10,000+) | 281 | 25 | 256 | 8.90 |

## 5. Gender Slicer Baseline Verification

| Gender | Total_Employees | Employees_Left | Employees_Retained | Attrition_Rate_Pct |
| --- | --- | --- | --- | --- |
| Male | 882 | 150 | 732 | 17.01 |
| Female | 588 | 87 | 501 | 14.80 |

## 6. Reconciliation Note

- Every dimension (`Department`, `TenureGroup`, `SalaryBand`, `Gender`) sums cleanly to `1,470` total employees and `237` employees who left.
- Cross-tool outputs match across Python, Oracle FreeSQL 26ai (`oracle_sql/01`–`04` and `oracle_sql/oracle_verification_output.txt`), and Power BI Desktop (`powerbi/Employee_Attrition_Dashboard.pbix`).