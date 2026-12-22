import streamlit as st
from analysis.salary_analysis import comparison
from pages.common import heading, chart, format_table, options
from visualizations import charts

def render(df, dark):
    heading('COMPENSATION / ORGANIZATIONS', 'Company analysis', 'Explore salary and bonus patterns by fictional employer.')
    year = st.selectbox('Year', ['All'] + options(df, 'year'))
    data = df if year == 'All' else df[df.year == year]
    summary = comparison(data, 'company').sort_values('average_salary', ascending=False)
    chart(charts.bar(summary, 'average_salary', 'company', dark))
    st.dataframe(format_table(summary), hide_index=True, width='stretch')
