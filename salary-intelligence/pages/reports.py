import streamlit as st
from analysis.salary_analysis import comparison
from pages.common import heading, options, format_table
from utils.report_generator import report_excel, report_pdf

def render(df, dark):
    heading('DELIVERABLES / EXPORT', 'Reports and downloads', 'Generate a report for the selected dataset.')
    roles = st.multiselect('Include roles', options(df, 'job_title'))
    data = df[df.job_title.isin(roles)] if roles else df
    st.caption(f'{len(data):,} records included.')
    st.dataframe(format_table(comparison(data, 'job_title')), hide_index=True, width='stretch')
    st.download_button('Download Excel report', report_excel(data), 'salary_report.xlsx')
    st.download_button('Download PDF report', report_pdf(data), 'salary_report.pdf', 'application/pdf')
