import pandas as pd
from config import COLUMNS, MONEY

NUMERIC = ['experience_years', *MONEY, 'year']

def normalize_columns(frame):
    out = frame.copy(deep=True)
    out.columns = [str(c).strip().lower().replace(' ', '_') for c in out.columns]
    if out.columns.duplicated().any():
        raise ValueError('Column names must be unique after normalization.')
    return out

def quality_report(frame):
    df = normalize_columns(frame)
    invalid = 0
    for col in NUMERIC:
        if col in df:
            values = pd.to_numeric(df[col], errors='coerce')
            bad = df[col].notna() & values.isna()
            if col in ['base_salary', 'total_compensation']:
                bad |= values.le(0)
            elif col != 'year':
                bad |= values.lt(0)
            invalid += int(bad.sum())
    missing = int(df.isna().sum().sum())
    return {'records': len(df), 'missing': missing, 'duplicates': int(df.duplicated().sum()),
            'invalid': invalid, 'completeness': 100 * (1 - missing / df.size) if df.size else 0}

def clean_dataset(frame, missing_method='drop'):
    df = normalize_columns(frame)
    absent = set(COLUMNS) - set(df.columns)
    if absent:
        raise ValueError('Missing required columns: ' + ', '.join(sorted(absent)))
    df = df[COLUMNS].copy()
    for col in set(COLUMNS) - set(NUMERIC):
        df[col] = df[col].astype('string').str.strip().replace('', pd.NA)
    for col in NUMERIC:
        df[col] = pd.to_numeric(df[col], errors='coerce')
    if missing_method == 'median':
        for col in ['experience_years', 'annual_bonus']:
            df[col] = df[col].fillna(df[col].median())
    elif missing_method != 'drop':
        raise ValueError('Unknown missing-value method.')
    df = df.dropna().drop_duplicates(subset='employee_id', keep='first')
    df = df[(df.base_salary > 0) & (df.annual_bonus >= 0) & (df.experience_years >= 0)
            & df.year.between(1900, 2100) & (df.year % 1 == 0)].copy()
    df['year'] = df.year.astype(int)
    df['total_compensation'] = df.base_salary + df.annual_bonus
    return df.reset_index(drop=True)
