from config import ROOT
from database.db_manager import load_records
import pandas as pd

def prepare(df=None, destination=None):
    if df is None:
        df = load_records()
    destination = destination or ROOT / 'powerbi' / 'datasets'
    destination.mkdir(parents=True, exist_ok=True)
    fact = df[['employee_id', 'company', 'job_title', 'department', 'country', 'city',
               'industry', 'experience_years', 'education', 'employment_type',
               'base_salary', 'annual_bonus', 'total_compensation', 'currency', 'year']].copy()
    dimensions = [
        ('dim_company', ['company'], 'company_key'),
        ('dim_role', ['job_title', 'department'], 'role_key'),
        ('dim_location', ['country', 'city'], 'location_key'),
        ('dim_year', ['year'], 'year_key')]
    for name, cols, key in dimensions:
        dim = fact[cols].drop_duplicates().sort_values(cols).reset_index(drop=True)
        dim.insert(0, key, range(1, len(dim)+1))
        dim.to_csv(destination / (name + '.csv'), index=False)
        fact = fact.merge(dim, on=cols, how='left', validate='many_to_one').drop(columns=cols)
    fact.to_csv(destination / 'fact_salary.csv', index=False)
    skills = df[['employee_id', 'skills']].assign(skill=df.skills.str.split(',')).explode('skill')
    skills['skill'] = skills.skill.str.strip()
    dim_skill = pd.DataFrame({'skill': sorted(skills.skill.unique())})
    dim_skill.insert(0, 'skill_key', range(1, len(dim_skill)+1))
    dim_skill.to_csv(destination / 'dim_skill.csv', index=False)
    bridge = skills.merge(dim_skill, on='skill', validate='many_to_one')[['employee_id', 'skill_key']]
    bridge.to_csv(destination / 'bridge_employee_skill.csv', index=False)
    df.to_csv(destination / 'salary_records.csv', index=False)
    return destination

if __name__ == '__main__':
    print(prepare())
