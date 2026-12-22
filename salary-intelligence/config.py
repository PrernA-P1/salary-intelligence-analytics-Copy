from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
DB = DATA / 'salary.sqlite3'
PROCESSED = DATA / 'processed'
RAW = DATA / 'raw'
EXPORTS = ROOT / 'exports'
SEED = 42
SKILLS = ['Python', 'SQL', 'Excel', 'Power BI', 'Tableau', 'Java']
COLUMNS = ['employee_id', 'company', 'job_title', 'department', 'industry', 'country', 'city', 'experience_years', 'education', 'skills', 'employment_type', 'base_salary', 'annual_bonus', 'total_compensation', 'currency', 'year']
MONEY = ['base_salary', 'annual_bonus', 'total_compensation']
