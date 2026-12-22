# Power BI Desktop setup

Run `python -m powerbi.prepare` from the project root to regenerate the CSV files in `powerbi/datasets`.

1. Open Power BI Desktop and use Get Data > Text/CSV to import each dimension, the fact and the bridge. Set key columns and year to Whole number, employee_id to Text, and pay columns to Fixed decimal or Decimal number.
2. In Model view create one-to-many, single-direction relationships from dim_company[company_key], dim_role[role_key], dim_location[location_key], and dim_year[year_key] to their matching fact_salary columns.
3. Relate dim_skill[skill_key] to bridge_employee_skill[skill_key]. For skill filtering, create a relationship from fact_salary[employee_id] to bridge_employee_skill[employee_id] and set its cross-filter direction to Both. This permits skill selections to filter salaries through the bridge. Avoid adding other ambiguous paths.
4. Import theme.json using View > Themes > Browse for themes. Add the measures in dax_measures.md.
5. Build an overview page with cards for Employee Count, Average Salary, Median Salary and Average Bonus. Add a line chart with dim_year[year] and Average Salary, and bar charts using dim_role[job_title] and dim_company[company].
6. Add slicers for year, city, company and role. Create a detail page with a salary distribution and experience scatter plot. Label the report as synthetic data.

This package contains source data and instructions. A PBIX file has not been created or verified in Power BI Desktop.
