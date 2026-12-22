import streamlit as st
from config import ROOT
from pages.common import heading

def render(df, dark):
    heading('BUSINESS INTELLIGENCE / EXPORT', 'Power BI integration',
            'Use the prepared star schema and measures in Power BI Desktop.')
    st.markdown((ROOT / 'powerbi/data_model.md').read_text(encoding='utf-8'))
    st.markdown((ROOT / 'powerbi/dax_measures.md').read_text(encoding='utf-8'))
    st.download_button('Download theme JSON', (ROOT / 'powerbi/theme.json').read_bytes(), 'theme.json', 'application/json')
    st.caption('CSV tables are available in powerbi/datasets in the project folder.')
