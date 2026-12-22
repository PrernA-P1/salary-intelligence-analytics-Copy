import streamlit as st
import plotly.express as px
from analysis.salary_analysis import filter_records, metrics, comparison, money
from visualizations import charts
from pages.common import heading, cards, options, chart

def render(df, dark):
    heading('WORKFORCE INTELLIGENCE / OVERVIEW', 'Executive dashboard',
            'Explore compensation patterns across the synthetic India salary dataset.')
    with st.expander('Dashboard filters', expanded=True):
        cols = st.columns(4)
        selections = {}
        for col, label, key in zip(cols, ['Year', 'Industry', 'Location', 'Role'],
                                   ['year', 'industry', 'city', 'job_title']):
            selections[key] = col.multiselect(label, options(df, key), key='dash_' + key)
    data = filter_records(df, selections)
    if data.empty:
        st.info('No records match these filters. Broaden your selection.')
        return
    m = metrics(data)
    cards([('Employees', f"{m['employees']:,}"), ('Average salary', money(m['average'])),
           ('Median salary', money(m['median'])), ('Companies', str(m['companies']))])
    cards([('Highest salary', money(m['highest'])), ('Lowest salary', money(m['lowest'])),
           ('Average bonus', money(m['bonus'])), ('Total compensation', money(m['compensation']))])
    st.subheader('Compensation overview')
    left, right = st.columns(2)
    with left:
        st.markdown('**Average salary by role**')
        chart(charts.bar(comparison(data, 'job_title'), 'average_salary', 'job_title', dark))
    with right:
        st.markdown('**Salary distribution**')
        chart(charts.histogram(data, dark))
    left, right = st.columns(2)
    with left:
        st.markdown('**Experience and salary**')
        chart(charts.scatter(data, dark))
    with right:
        st.markdown('**Salary by company**')
        chart(charts.bar(comparison(data, 'company'), 'company', 'average_salary', dark))
    left, right = st.columns(2)
    with left:
        st.markdown('**Salary by industry**')
        chart(charts.bar(comparison(data, 'industry'), 'industry', 'average_salary', dark))
    with right:
        st.markdown('**Salary by location**')
        chart(charts.bar(comparison(data, 'city'), 'city', 'average_salary', dark))
    left, right = st.columns(2)
    with left:
        st.markdown('**Salary trend by year**')
        trend = comparison(data, 'year').sort_values('year')
        chart(charts.style(px.line(trend, x='year', y='average_salary', markers=True), dark))
    with right:
        st.markdown('**Base salary and bonus by role**')
        v = comparison(data, 'job_title').melt(id_vars='job_title', value_vars=['average_salary', 'average_bonus'],
                                              var_name='component', value_name='amount')
        chart(charts.bar(v, 'job_title', 'amount', dark, 'component'))
