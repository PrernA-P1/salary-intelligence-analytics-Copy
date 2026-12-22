import streamlit as st
from analysis.salary_analysis import filter_records, comparison, money
from pages.common import heading, options, cards, chart, format_table
from visualizations import charts

def render(df, dark):
    heading('COMPENSATION / BENCHMARKS', 'Salary comparison', 'Compare selected cohorts using the same filters.')
    companies = options(df, 'company')
    selected = st.multiselect('Companies', companies, default=companies[:2])
    roles = st.multiselect('Job roles', options(df, 'job_title'))
    cols = st.columns(4)
    filters = dict(company=selected, job_title=roles)
    for col, label, key in zip(cols, ['Location', 'Industry', 'Education', 'Year'],
                               ['city', 'industry', 'education', 'year']):
        filters[key] = col.multiselect(label, options(df, key))
    band = st.selectbox('Experience level', ['All', '0–2 years', '3–5 years', '6–10 years', '11+ years'])
    data = filter_records(df, filters)
    if band != 'All':
        low, high = {'0–2 years': (0, 3), '3–5 years': (3, 6), '6–10 years': (6, 11), '11+ years': (11, float('inf'))}[band]
        data = data[data.experience_years.ge(low) & data.experience_years.lt(high)]
    if not selected or data.empty:
        st.info('Select at least one company with matching records.')
        return
    summary = comparison(data, 'company').set_index('company').reindex(selected).dropna().reset_index()
    if len(summary) >= 2:
        a, b = summary.iloc[0], summary.iloc[1]
        diff = b.average_salary - a.average_salary
        cards([('First company', a['company']), ('Second company', b['company']),
               ('Average difference', money(diff)), ('Difference vs first', f'{diff/a.average_salary:.1%}')])
    chart(charts.bar(summary, 'company', 'average_salary', dark))
    st.dataframe(format_table(summary), width='stretch', hide_index=True)
    data = data.assign(experience_band=__import__('pandas').cut(data.experience_years, [-1, 3, 6, 11, 100],
                          labels=['0–2', '3–5', '6–10', '11+'], right=False))
    left, right = st.columns(2)
    with left:
        st.markdown('**Experience breakdown**')
        chart(charts.bar(comparison(data, ['experience_band', 'company']), 'experience_band', 'average_salary', dark, 'company'))
    with right:
        st.markdown('**Location breakdown**')
        chart(charts.bar(comparison(data, ['city', 'company']), 'city', 'average_salary', dark, 'company'))
    st.markdown('**Role and bonus detail**')
    st.dataframe(format_table(comparison(data, ['company', 'job_title'])), width='stretch', hide_index=True)
