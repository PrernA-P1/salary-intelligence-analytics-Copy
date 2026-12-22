import streamlit as st
from config import DB
from database.db_manager import load_records
from database.initialize_db import initialize
from pages import dashboard, salary_comparison, salary_simulator, skills_analysis, company_analysis
from pages import excel_explorer, sql_analytics, advanced_statistics, powerbi, reports

st.set_page_config(page_title='Salary Intelligence', page_icon='◈', layout='wide',
                   initial_sidebar_state='expanded')

@st.cache_data
def get_data():
    if not DB.exists():
        initialize()
    return load_records()

with st.sidebar:
    st.markdown('## ◈ Salary Intelligence')
    st.caption('COMPENSATION WORKSPACE')
    page = st.radio('Workspace', ['Executive Dashboard', 'Salary Comparison', 'What-If Simulator',
        'Skills Intelligence', 'Company Analysis', 'Excel Data Explorer', 'SQL Analytics',
        'Advanced Statistics', 'Power BI Integration', 'Reports and Downloads'])
    st.divider()
    dark = st.toggle('Dark workspace', value=False)
    st.caption('Synthetic dataset · India · INR')

bg, panel, ink, muted, border = ('#101D24', '#182A34', '#E6F0F2', '#A3BAC3', '#304652') if dark else (
    '#F5F8F9', '#FFFFFF', '#123A43', '#52717A', '#DCE7EA')
st.markdown(f"""<style>
.stApp {{background:{bg}; color:{ink};}}
[data-testid="stSidebar"] {{background:{panel};}}
.stApp h1,.stApp h2,.stApp h3,.stApp p,.stApp label {{color:{ink};}}
[data-testid="stCaptionContainer"] p {{color:{muted};}}
.block-container {{padding-top:3.5rem; max-width:1600px;}}
.eyebrow {{font-size:.72rem; font-weight:700; letter-spacing:.14em; color:#247C89; margin-bottom:.15rem;}}
.metric-card {{background:{panel}; border:1px solid {border}; border-top:3px solid #247C89;
border-radius:12px; padding:15px 16px; min-height:95px; margin:5px 0 12px;}}
.metric-card span {{display:block; color:{muted}; font-size:.82rem; font-weight:600;}}
.metric-card strong {{display:block; color:{ink}; font-size:clamp(1.05rem,1.7vw,1.8rem); margin-top:5px;}}
[data-testid="stExpander"] {{background:{panel}; border-color:{border}; border-radius:12px;}}
</style>""", unsafe_allow_html=True)

routes = {'Executive Dashboard': dashboard, 'Salary Comparison': salary_comparison,
          'What-If Simulator': salary_simulator, 'Skills Intelligence': skills_analysis,
          'Company Analysis': company_analysis, 'Excel Data Explorer': excel_explorer,
          'SQL Analytics': sql_analytics, 'Advanced Statistics': advanced_statistics,
          'Power BI Integration': powerbi, 'Reports and Downloads': reports}
try:
    data = get_data()
except Exception as exc:
    st.error(f'Database could not be loaded. Run python -m database.initialize_db. Details: {exc}')
    st.stop()
routes[page].render(data, dark)
