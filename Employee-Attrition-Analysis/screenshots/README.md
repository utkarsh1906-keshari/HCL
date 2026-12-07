# Screenshots Directory Guide

## Captured Power BI Desktop Screenshots (Verified)
1. `01_powerbi_overview.png` — Full Power BI Dashboard (`1,470` total, `237` left, `1,233` retained, `16.12%` attrition rate)
2. `02_powerbi_slicer_dept.png` — Filtered by Department slicer (`Sales`: `446` total, `92` left, `20.63%`)
3. `03_powerbi_slicer_gender.png` — Filtered by Gender slicer (`Female`: `588` total, `87` left, `14.80%`)
4. `04_powerbi_drilldown.png` — Department chart drilled down on `Sales` (`Sales Representative`: `39.76%`, `Sales Executive`: `17.48%`, `Manager`: `5.41%`)

## Generated Python Charts & Diagrams (`documentation/`)
- `documentation/ER_Diagram.png` — Star Schema diagram
- `documentation/charts/01_overall_attrition.png` .. `05_job_role_attrition.png` — Python EDA charts

## Captured Oracle SQL Screenshots (Verified Live on Oracle FreeSQL 26ai)
5. `05_oracle_tables.png` — Created Star Schema tables (`DIM_DEPARTMENT`, `DIM_JOB_ROLE`, `DIM_SALARY_BAND`, `DIM_TENURE_GROUP`, `FACT_EMPLOYEE_ATTRITION`) and 4 indexes
6. `06_oracle_query_results.png` — Executed SQL views (`VW_OVERALL_ATTRITION_KPI`, `VW_DEPT_ATTRITION`, etc.) & verified KPI results (`1,470` total, `237` left, `16.12%` attrition rate)

All screenshots are embedded in `documentation/Project_Report.pdf`.
