import streamlit as st
import pandas as pd
from analysis.salary_analysis import simulate, money, comparison
from pages.common import heading, cards, options, chart, format_table
from visualizations import charts

def render(df, dark):
    heading('COMPENSATION / SCENARIOS', 'What-if salary simulator',
            'Model a salary change instantly. Benchmarks use synthetic records.')
    left, right = st.columns(2)
    with left:
        salary = st.number_input('Current annual base salary (INR)', min_value=0, value=400000, step=10000)
        current_role = st.selectbox('Current role', options(df, 'job_title'))
        experience = st.number_input('Current experience (years)', min_value=0.0, max_value=60.0, value=3.0, step=.5)
    with right:
        company = st.selectbox('Target company', options(df, 'company'))
        role = st.selectbox('Target role', options(df, 'job_title'))
        city = st.selectbox('Target location', options(df, 'city'))
    mode = st.radio('Calculate using', ['Increment percentage', 'Expected annual salary'], horizontal=True)
    if mode == 'Increment percentage':
        pct = st.number_input('Expected increment (%)', min_value=-100.0, max_value=1000.0, value=20.0, step=1.0)
    else:
        target = st.number_input('Expected annual salary (INR)', min_value=0, value=480000, step=10000)
        if salary == 0:
            st.info('Enter a positive current salary to calculate a percentage.')
            return
        pct = (target / salary - 1) * 100
    result = simulate(salary, pct)
    cards([('Expected annual', money(result['annual'])), ('Monthly base', money(result['monthly'])),
           ('Annual change', money(result['increase'])), ('Change', f'{pct:.1f}%')])
    cohort = df[(df.job_title == role) & (df.city == city)]
    if cohort.empty:
        st.info('No matching role and location records for a benchmark.')
    else:
        avg = cohort.base_salary.mean()
        cards([('Role / city average', money(avg)), ('Expected gap', money(result['annual'] - avg)),
               ('Benchmark records', str(len(cohort)))])
    values = [('Current base', salary), ('Expected base', result['annual'])]
    if not cohort.empty:
        values.append(('Role / city average', cohort.base_salary.mean()))
    chart(charts.bar(pd.DataFrame(values, columns=['scenario', 'salary']), 'scenario', 'salary', dark))
    selected = df[(df.company == company) & (df.job_title == role) & (df.city == city)]
    st.markdown('**Target company benchmark**')
    if selected.empty:
        st.info('No records match this company, role and location.')
    else:
        st.dataframe(format_table(comparison(selected, 'company')), hide_index=True, width='stretch')
    current = df[(df.job_title == current_role) & df.experience_years.between(max(0, experience-2), experience+2)]
    if not current.empty:
        st.caption(f'Current-role benchmark within ±2 years of experience: {money(current.base_salary.mean())} ({len(current)} records).')
    st.caption('Monthly base excludes bonuses. Benchmarks are synthetic.')
