QUERIES = {
    'Highest average salary by company': """SELECT c.name AS company, ROUND(AVG(e.base_salary), 0) AS average_salary,
COUNT(*) AS employees FROM employees e JOIN companies c USING(company_id)
GROUP BY c.name HAVING COUNT(*) >= 10 ORDER BY average_salary DESC""",
    'Median compensation by role': """WITH ranked AS (
SELECT job_title, total_compensation, ROW_NUMBER() OVER (PARTITION BY job_title ORDER BY total_compensation) AS rn,
COUNT(*) OVER (PARTITION BY job_title) AS n FROM salary_records)
SELECT job_title, AVG(total_compensation) AS median_compensation FROM ranked
WHERE rn IN ((n+1)/2, (n+2)/2) GROUP BY job_title ORDER BY median_compensation DESC""",
    'Entry vs experienced': """SELECT CASE WHEN experience_years < 3 THEN 'Under 3 years'
WHEN experience_years >= 10 THEN '10+ years' ELSE '3–9 years' END AS band,
AVG(base_salary) AS average_salary, COUNT(*) AS employees FROM employees
GROUP BY band ORDER BY average_salary""",
    'Highest paying locations': """SELECT l.city, AVG(e.base_salary) AS average_salary FROM employees e
JOIN locations l USING(location_id) GROUP BY l.city ORDER BY average_salary DESC""",
    'Company bonuses': """SELECT company, AVG(annual_bonus) AS average_bonus FROM salary_records
GROUP BY company ORDER BY average_bonus DESC""",
    'Experience trend': """SELECT CAST(experience_years AS INTEGER) AS years, AVG(base_salary) AS average_salary
FROM employees GROUP BY years ORDER BY years""",
    'Skill compensation': """SELECT s.name AS skill, AVG(e.base_salary) AS average_salary, COUNT(*) AS employees
FROM employee_skills es JOIN skills s USING(skill_id) JOIN employees e USING(employee_id)
GROUP BY s.name ORDER BY average_salary DESC""",
    'Company rankings': """WITH averages AS (SELECT company, AVG(base_salary) AS avg_salary
FROM salary_records GROUP BY company)
SELECT company, avg_salary, RANK() OVER (ORDER BY avg_salary DESC) AS rank,
DENSE_RANK() OVER (ORDER BY avg_salary DESC) AS dense_rank FROM averages ORDER BY rank""",
    'Above average roles': """SELECT job_title, AVG(base_salary) AS average_salary FROM salary_records
GROUP BY job_title HAVING AVG(base_salary) > (SELECT AVG(base_salary) FROM employees)""",
}
