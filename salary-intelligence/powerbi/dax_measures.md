# DAX measures

Create these measures on `fact_salary`. Format salary measures as INR and growth as a percentage.

```dax
Average Salary = AVERAGE(fact_salary[base_salary])
Median Salary = MEDIAN(fact_salary[base_salary])
Total Compensation = SUM(fact_salary[total_compensation])
Average Bonus = AVERAGE(fact_salary[annual_bonus])
Employee Count = DISTINCTCOUNT(fact_salary[employee_id])
Salary Difference = MAX(fact_salary[base_salary]) - MIN(fact_salary[base_salary])
Previous Year Salary =
    VAR CurrentYear = SELECTEDVALUE(dim_year[year])
    RETURN IF(NOT ISBLANK(CurrentYear),
        CALCULATE([Average Salary], REMOVEFILTERS(dim_year), dim_year[year] = CurrentYear - 1))
Salary Growth Percentage = DIVIDE([Average Salary] - [Previous Year Salary], [Previous Year Salary])
Highest Paying Company =
    CONCATENATEX(
        TOPN(1, ADDCOLUMNS(VALUES(dim_company[company]), "Pay", [Average Salary]),
            [Pay], DESC, dim_company[company], ASC),
        dim_company[company], ", ")
```

Growth requires a single year in the current filter context. Salary Difference is the range of individual base salaries within the current context.
