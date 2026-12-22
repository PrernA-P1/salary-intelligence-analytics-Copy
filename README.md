# Salary Intelligence & Compensation Analytics Platform

A Streamlit analytics workspace with an interactive executive dashboard, cohort comparisons, salary scenarios, skills analysis, Excel and CSV cleaning, SQL exploration, statistics, reporting and Power BI preparation.

## Data and limitations

The bundled data is **synthetic**. Companies, employee identifiers and pay observations are fictional. All pay is annual INR and all locations are in India. Values are designed to exercise the analytics, and cannot establish actual market salaries. The generator uses a fixed random seed and deliberately introduces missing values, invalid values and duplicate rows. Cleaning removes invalid records and duplicates. Public job-posting ranges do not provide the complete employee-level bonus, skills and experience fields required here.

## Run on Windows

Install Python 3.11 or newer. Open PowerShell in this folder and run the following commands.

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m database.initialize_db
.\.venv\Scripts\python.exe -m powerbi.prepare
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Open the local address printed by Streamlit. The application initializes the database automatically if it does not exist. Running the initialization command explicitly regenerates the bundled synthetic database and sample CSV files.

## Explore

- Executive Dashboard filters the KPI cards and eight interactive charts.
- Salary Comparison compares multiple companies and roles with location, education, industry, experience and year filters.
- What-If Simulator calculates annual and monthly base pay from a percentage or a target salary. Benchmarks use the selected synthetic cohorts.
- Skills Intelligence shows descriptive associations and common combinations. Skills may overlap, and the figures do not establish causality.
- Excel Data Explorer accepts CSV and XLSX files, checks required columns, reports quality issues, cleans a copy, and exports the filtered result.
- SQL Analytics runs editable queries against a read-only SQLite connection. Choose a business question to load an example.
- Advanced Statistics includes IQR flags, correlations, trends and an optional synthetic-data prediction model with holdout metrics.
- Power BI Integration provides a star schema, CSV tables, DAX measures and a theme. Follow `powerbi/data_model.md` in Power BI Desktop. No PBIX is included.
- Reports and Downloads generates Excel and PDF reports for the selected roles.

## Upload format

Use the columns in `data/processed/synthetic_salary_clean.csv` as a template. Column names are normalized to lowercase with spaces converted to underscores. Required columns are employee_id, company, job_title, department, industry, country, city, experience_years, education, skills, employment_type, base_salary, annual_bonus, total_compensation, currency and year. Separate skills with commas. Numeric pay columns must use consistent units. Cleaning recalculates total compensation as base plus bonus. The original upload is never modified.

## Architecture

`app.py` routes the workspace pages. `database/` contains the relational schema, generator and access functions. `analysis/` contains calculations and optional prediction. `visualizations/` holds Plotly chart helpers. `utils/` handles cleaning, Excel and reports. `sql_queries/` contains the query catalog. `powerbi/` contains the star schema export and setup materials.

The normalized database has company, role, location and skill dimensions, an employee fact table and an employee-skill bridge. The `salary_records` view provides a flat analytical interface.

## Verify

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Tests cover cleaning, relational integrity, example queries, read-only queries, comparison filters, salary calculations, Excel and PDF exports, and navigation through all pages.

## Data files

`data/raw/synthetic_salary_raw.csv` contains intentional quality issues. `data/processed/synthetic_salary_clean.csv` and `data/salary.sqlite3` contain cleaned records. `powerbi/datasets/` contains the generated fact and dimension tables. Downloads are generated in memory.

Screenshots of the running application are in `screenshots/`.
