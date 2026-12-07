# Employee Attrition Analysis (Project No. 10)

An end-to-end **HR Data Analytics** project built with **Python**, **Oracle SQL**, and **Power BI** using the authentic **IBM HR Analytics Employee Attrition & Performance** dataset (`1,470` employee records).

---

## 1. Problem Statement
Employee turnover increases hiring and training costs and disrupts team productivity. This project cleans and analyzes employee records, stores them in an Oracle Star Schema database, verifies KPI calculations across Python, Oracle SQL, and Power BI, and presents an interactive HR Analytics Dashboard with **Department** and **Gender** slicers plus **Department → Job Role drill-down**.

### Consistent KPI Formula
$$\text{Attrition Rate (\%)} = \left(\frac{\text{Employees Who Left}}{\text{Total Employees}}\right) \times 100$$

- **Total Employees:** `1,470`
- **Employees Who Left:** `237`
- **Employees Retained:** `1,233`
- **Overall Attrition Rate:** `16.12%`

---

## 2. Tools & Technologies
- **Python 3.12** (`pandas`, `numpy`, `matplotlib`, `seaborn`, `jupyter`, `oracledb`) — Data cleaning, EDA, and test verification
- **Oracle SQL** (`DDL`, `INSERT` data load, analytical queries, views) — Relational Star Schema storage and KPI aggregation
- **Power BI Desktop** — Interactive HR Analytics Dashboard with KPI cards, slicers, and drill-down

---

## 3. Dataset Source
- **Dataset:** IBM HR Analytics Employee Attrition & Performance (`WA_Fn-UseC_-HR-Employee-Attrition.csv`)
- **Size:** `1,470` rows × `35` original columns (`0` missing values, `0` duplicate rows)
- **Raw Data Policy:** The untouched raw CSV is preserved in `data/raw/`. All derived columns (`AttritionFlag`, `TenureGroup`, `SalaryBand`, `SalaryOutlierFlag`) are saved separately to `data/cleaned/hr_employee_attrition_cleaned.csv`.

---

## 4. Repository Structure
```text
Employee-Attrition-Analysis/
├── README.md
├── .gitignore
├── data/
│   ├── raw/WA_Fn-UseC_-HR-Employee-Attrition.csv
│   └── cleaned/hr_employee_attrition_cleaned.csv
├── python/
│   ├── data_cleaning.py
│   └── employee_attrition_eda.ipynb
├── oracle_sql/
│   ├── 01_create_tables.sql
│   ├── 02_load_data.sql
│   ├── 03_analysis_queries.sql
│   ├── 04_create_views.sql
│   ├── oracle_verification_output.txt
│   └── run_oracle_scripts.py
├── powerbi/
│   ├── Employee_Attrition_Dashboard.pbix
│   ├── Employee_Attrition_Dashboard.pbip
│   ├── Employee_Attrition_Dashboard.Report/
│   └── Employee_Attrition_Dashboard.SemanticModel/
├── documentation/
│   ├── Employee_Attrition_Analysis_Final_Report.pdf
│   ├── Project_Report.pdf
│   ├── Data_Quality_Report.pdf
│   ├── Insights_Summary.pdf
│   ├── Beginner_Explanation_Guide.pdf
│   ├── Beginner_Explanation_Guide.md
│   ├── Problem_Statement_and_KPIs.md
│   ├── ER_Diagram.png
│   ├── charts/
│   └── build_pdfs.py
├── testing/
│   ├── run_test_cases.py
│   ├── verify_calculations.py
│   ├── Test_Report.md
│   └── Calculation_Verification.md
├── screenshots/
│   ├── 01_powerbi_overview.png
│   ├── 02_powerbi_slicer_dept.png
│   ├── 03_powerbi_slicer_gender.png
│   ├── 04_powerbi_drilldown.png
│   ├── 05_oracle_tables.png
│   ├── 06_oracle_query_results.png
│   └── README.md
└── demo/
    └── Demo_Recording_Script.md
```

**Consolidated Submission Report:** [Employee_Attrition_Analysis_Final_Report.pdf](documentation/Employee_Attrition_Analysis_Final_Report.pdf) (`25` pages combining `Project_Report.pdf`, `Data_Quality_Report.pdf`, `Insights_Summary.pdf`, and `Beginner_Explanation_Guide.pdf`).

---

## 5. Installation & Setup Requirements
1. **Python 3.10+**: Install dependencies if not already present:
   ```bash
   pip install pandas numpy matplotlib seaborn jupyter oracledb
   ```
2. **Oracle Database** (Oracle Database 23ai Free, Oracle 21c XE, Oracle Cloud Free Tier, or Oracle Live SQL) + optional **Oracle SQL Developer / SQLcl**.
3. **Power BI Desktop** (Windows, free via Microsoft Store).

---

## 6. How to Run & Reproduce Results

### Step A: Run Python Cleaning, EDA, Verification & Tests
```bash
# 1. Clean raw CSV and export cleaned dataset
python python/data_cleaning.py

# 2. Execute the Jupyter EDA notebook
jupyter execute --inplace python/employee_attrition_eda.ipynb

# 3. Run the 3 mandatory edge-case tests
python testing/run_test_cases.py

# 4. Run cross-tool calculation verification
python testing/verify_calculations.py
```

### Step B: Execute Oracle SQL Scripts (Verified Live on Oracle FreeSQL 26ai)
**Verified Execution Summary (Oracle FreeSQL / AI Database 26ai):**
- Executed `01_create_tables.sql`, `02_load_data.sql` (`SET DEFINE OFF;` ran cleanly), `03_analysis_queries.sql` (all `9` analytical queries), and `04_create_views.sql` (`6` views created).
- Verified `1,470` fact rows, `237` left, `1,233` retained, `16.12%` attrition rate, and exact department/tenure/salary-band parity with Python and Power BI.
- Genuine Oracle FreeSQL screenshots saved in `screenshots/`:
  - **Tables & Schema:** [05_oracle_tables.png](screenshots/05_oracle_tables.png)
  - **Views & Query Results:** [06_oracle_query_results.png](screenshots/06_oracle_query_results.png)
- Full verbatim execution output archived in `oracle_sql/oracle_verification_output.txt`.

**To Re-run in Oracle SQL Developer / SQL*Plus / Oracle FreeSQL:**
Run the SQL files in order:
1. `oracle_sql/01_create_tables.sql` (creates Star Schema tables & indexes)
2. `oracle_sql/02_load_data.sql` (loads dimension tables + 1,470 employee rows)
3. `oracle_sql/03_analysis_queries.sql` (runs KPI and breakdown queries)
4. `oracle_sql/04_create_views.sql` (creates 6 reporting views)

**Option 2 — Automated Python Runner (`oracledb`):**
Set environment variables (never commit credentials) and run:
```powershell
$env:ORACLE_USER="your_username"
$env:ORACLE_PASSWORD="your_password"
$env:ORACLE_DSN="localhost:1521/FREEPDB1"
python oracle_sql/run_oracle_scripts.py
```

### Step C: Open Power BI Dashboard (`.pbix`)
1. Double-click `powerbi/Employee_Attrition_Dashboard.pbix` (opens directly in Power BI Desktop with all 1,470 rows, DAX measures, slicers, and `Department → JobRole` drill-down preloaded and verified).
2. *(Optional)* To inspect or edit the plain-text source project, open `powerbi/Employee_Attrition_Dashboard.pbip`.
3. Verified interactive tests (all screenshots saved in `screenshots/`):
   - **Overview:** `1,470` Total Employees | `237` Left | `1,233` Retained | `16.12%` Attrition Rate ([01_powerbi_overview.png](screenshots/01_powerbi_overview.png))
   - **Department Slicer (`Sales`):** `446` Total | `92` Left | `354` Retained | `20.63%` Attrition Rate ([02_powerbi_slicer_dept.png](screenshots/02_powerbi_slicer_dept.png))
   - **Gender Slicer (`Female`):** `588` Total | `87` Left | `501` Retained | `14.80%` Attrition Rate ([03_powerbi_slicer_gender.png](screenshots/03_powerbi_slicer_gender.png))
   - **Drill-Down (`Department → Sales → JobRole`):** `Sales Representative` = `39.76%`, `Sales Executive` = `17.48%`, `Manager` = `5.41%` ([04_powerbi_drilldown.png](screenshots/04_powerbi_drilldown.png))

### Step D: Rebuild PDF Documentation & Consolidated Report
All four individual reports and the consolidated submission PDF ([Employee_Attrition_Analysis_Final_Report.pdf](documentation/Employee_Attrition_Analysis_Final_Report.pdf)) can be rebuilt anytime via:
```bash
python documentation/build_pdfs.py
```

### Step E: Demo Video Recording (**Pending**)
The final screen-recorded demo video (`demo/Project_Demo.mp4`) is **pending** user recording. Follow the 3–5 minute Windows Game Bar walkthrough in [Demo_Recording_Script.md](demo/Demo_Recording_Script.md) and save the recording as `demo/Project_Demo.mp4`.

---

## 7. Key Business Insights
1. **Early-Tenure Turnover (`0-2 Years`):** Employees with `0-2 Years` at the company have **`29.82%`** attrition (`102/342`), compared to **`13.82%`** (`3-5 Years`), **`12.28%`** (`6-10 Years`), and **`8.13%`** (`11+ Years`).
2. **Department & Role Concentration (`Sales Representative`):** `Sales` leads department attrition at **`20.63%`** (`92/446`), driven largely by **`Sales Representative`** roles at **`39.76%`** (`33/83`).
3. **Lower Salary Band Risk (`< 3,000`):** Employees in the **`Low (<3,000)`** monthly income band exhibit **`28.61%`** attrition (`113/395`), compared to **`8.90%`** (`25/281`) in **`Executive (10,000+)`**.

---

## 8. Final Quality Control Checklist
| Deliverable / Verification | Status |
|---|---|
| Raw IBM HR dataset preserved & cleaned CSV exported (`1,470` rows) | **COMPLETED** |
| Python cleaning script & EDA notebook executed (`5` charts generated) | **COMPLETED** |
| Mandatory test cases (`TC-01`, `TC-02`, `TC-03`) & cross-tool KPI verification | **COMPLETED** |
| Oracle SQL scripts (`01`–`04` + Python runner) authored | **COMPLETED** |
| Power BI Dashboard (`Employee_Attrition_Dashboard.pbix` + `.pbip`) built, reopened & verified | **COMPLETED** |
| Power BI Overview, Department slicer, Gender slicer & Drill-Down screenshots (`screenshots/01`–`04`) | **COMPLETED** |
| PDF reports & consolidated PDF (`Employee_Attrition_Analysis_Final_Report.pdf`, `25` pages) rebuilt & verified | **COMPLETED** |
| Live Oracle SQL execution & Oracle screenshots (`05_oracle_tables.png`, `06_oracle_query_results.png`) | **COMPLETED** (verified on Oracle FreeSQL 26ai: `1,470` rows, `9` queries, `6` views) |
| Screen-recorded demo video (`demo/Project_Demo.mp4`) | **PENDING** (awaiting manual Windows Game Bar recording using `demo/Demo_Recording_Script.md`) |
