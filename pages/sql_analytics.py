import sqlite3
from contextlib import closing
import pandas as pd
import streamlit as st
from config import DB
from sql_queries.catalog import QUERIES
from pages.common import heading

def execute_query(sql, path=DB, limit=10000):
    with closing(sqlite3.connect(path.resolve().as_uri() + '?mode=ro', uri=True)) as con:
        con.execute('PRAGMA query_only = ON')
        cursor = con.execute(sql)
        if cursor.description is None:
            raise ValueError('Enter a query that returns a result table.')
        return pd.DataFrame(cursor.fetchmany(limit), columns=[c[0] for c in cursor.description])

def render(df, dark):
    heading('DATA WORKSPACE / QUERY', 'SQL analytics', 'Explore the SQLite database with editable, read-only queries.')
    with st.expander('Database schema'):
        st.code('companies ──< employees >── roles\nlocations ──< employees ──< employee_skills >── skills', language=None)
        st.caption('The salary_records view joins dimensions into a flat analytical table.')
        st.code('employees(employee_id, company_id, role_id, location_id, experience_years, base_salary, annual_bonus, year)\ncompanies(company_id, name)\nroles(role_id, job_title, department)\nlocations(location_id, country, city)\nskills(skill_id, name)\nemployee_skills(employee_id, skill_id)', language='sql')
    example = st.selectbox('Business question', list(QUERIES))
    sql = st.text_area('SQL query', value=QUERIES[example], height=200, key='sql_' + example)
    st.caption('Use SELECT or WITH to explore the data. Results are limited to 10,000 rows.')
    if st.button('Run query', type='primary'):
        try:
            result = execute_query(sql)
            st.dataframe(result, hide_index=True, width='stretch')
            st.download_button('Download query results', result.to_csv(index=False), 'query_results.csv', 'text/csv')
        except (sqlite3.Error, ValueError, pd.errors.DatabaseError) as exc:
            st.error(f'Query could not be completed: {exc}')
    with st.expander('SQL reference'):
        st.markdown('**SELECT** chooses fields. **WHERE** filters rows. **GROUP BY** aggregates rows. **HAVING** filters groups. **JOIN** combines tables. **WITH** defines a common table expression. **OVER** defines a window. **ORDER BY** sorts results.')
