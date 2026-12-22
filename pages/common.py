import streamlit as st
from analysis.salary_analysis import money

def heading(kicker, title, description):
    st.markdown(f'<div class="eyebrow">{kicker}</div>', unsafe_allow_html=True)
    st.title(title)
    st.caption(description)

def cards(items):
    cols = st.columns(len(items))
    for col, (label, value) in zip(cols, items):
        with col:
            st.markdown(f'<div class="metric-card"><span>{label}</span><strong>{value}</strong></div>',
                        unsafe_allow_html=True)

def options(df, col):
    return sorted(df[col].dropna().unique().tolist())

def chart(fig):
    st.plotly_chart(fig, width='stretch')

def format_table(df):
    result = df.copy()
    for col in result.columns:
        if any(word in col for word in ['salary', 'bonus', 'compensation']) and result[col].dtype.kind in 'if':
            result[col] = result[col].map(money)
    return result
