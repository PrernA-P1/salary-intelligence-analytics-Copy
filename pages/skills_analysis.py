import streamlit as st
from config import SKILLS
from analysis.skills_analysis import skill_rows, skill_summary
from analysis.salary_analysis import money
from analysis.salary_analysis import comparison
from pages.common import heading, chart, format_table, options
from visualizations import charts

def render(df, dark):
    heading('WORKFORCE / CAPABILITIES', 'Skills intelligence', 'Salary associations are descriptive and do not establish causation.')
    selected = st.multiselect('Skills to compare', SKILLS, default=['Python', 'SQL'])
    summary = skill_summary(df)
    if selected:
        summary = summary[summary.skill.isin(selected)]
    chart(charts.bar(summary.sort_values('average_salary'), 'skill', 'average_salary', dark))
    st.dataframe(format_table(summary), hide_index=True, width='stretch')
    st.subheader('Common skill combinations')
    combos = (df.groupby('skills').agg(employees=('employee_id', 'nunique'),
              average_salary=('base_salary', 'mean')).reset_index().nlargest(15, 'employees'))
    chart(charts.bar(combos, 'employees', 'skills', dark))
    st.dataframe(format_table(combos), hide_index=True, width='stretch')
    required = st.multiselect('Find employees with all selected skills', SKILLS, key='skill_intersection')
    if required:
        matched = df[df.skills.map(lambda value: set(required).issubset({s.strip() for s in value.split(',')}))]
        if matched.empty:
            st.info('No employees match this combination.')
        else:
            st.caption(f'{len(matched):,} matching employees · Average base {money(matched.base_salary.mean())}')
    role = st.selectbox('Job role for skill breakdown', options(df, 'job_title'))
    detail = skill_summary(df[df.job_title == role])
    st.dataframe(format_table(detail), hide_index=True, width='stretch')
