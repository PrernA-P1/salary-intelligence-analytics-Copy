def skill_rows(df):
    out = df.assign(skill=df.skills.fillna('').str.split(',')).explode('skill')
    out['skill'] = out.skill.str.strip()
    return out[out.skill.ne('')]

def skill_summary(df):
    return (skill_rows(df).groupby('skill')
            .agg(employees=('employee_id', 'nunique'), average_salary=('base_salary', 'mean'),
                 median_salary=('base_salary', 'median')).reset_index())
