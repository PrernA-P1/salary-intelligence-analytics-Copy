import pandas as pd

def filter_records(df, selections):
    result = df.copy()
    for column, values in selections.items():
        if values:
            result = result[result[column].isin(values)]
    return result

def metrics(df):
    if df.empty:
        return {}
    return dict(employees=df.employee_id.nunique(), average=df.base_salary.mean(),
                median=df.base_salary.median(), highest=df.base_salary.max(),
                lowest=df.base_salary.min(), bonus=df.annual_bonus.mean(),
                compensation=df.total_compensation.sum(), companies=df.company.nunique())

def comparison(df, group):
    return (df.groupby(group, dropna=False)
            .agg(employees=('employee_id', 'nunique'), average_salary=('base_salary', 'mean'),
                 median_salary=('base_salary', 'median'), average_bonus=('annual_bonus', 'mean'),
                 average_compensation=('total_compensation', 'mean')).reset_index())

def simulate(salary, increment):
    if salary < 0 or increment < -100:
        raise ValueError('Salary must be nonnegative and increment at least −100%.')
    expected = salary * (1 + increment / 100)
    return {'annual': expected, 'monthly': expected / 12, 'increase': expected - salary,
            'percentage': increment}

def money(value):
    n = int(round(abs(float(value))))
    s = str(n)
    if len(s) > 3:
        tail, head = s[-3:], s[:-3]
        groups = []
        while head:
            groups.insert(0, head[-2:])
            head = head[:-2]
        s = ','.join(groups + [tail])
    return ('−' if value < 0 else '') + '₹' + s
