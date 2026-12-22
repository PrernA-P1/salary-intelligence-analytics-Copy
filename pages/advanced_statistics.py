import streamlit as st
from analysis.statistical_analysis import outlier_bounds
from analysis.salary_analysis import money
from pages.common import heading, cards, chart
from visualizations import charts
import plotly.express as px

def render(df, dark):
    heading('ANALYTICS / STATISTICS', 'Advanced statistics', 'Descriptive analysis of the synthetic salary distribution.')
    s = df.base_salary
    low, high = outlier_bounds(s)
    out = df[(s < low) | (s > high)]
    cards([('Mean', money(s.mean())), ('Median', money(s.median())),
           ('Std. deviation', money(s.std())), ('IQR outliers', str(len(out)))])
    st.caption(f'IQR bounds: {money(low)} to {money(high)}. Values outside these bounds are flagged for review.')
    chart(charts.histogram(df, dark))
    st.markdown('**Numeric correlations**')
    corr = df[['experience_years', 'base_salary', 'annual_bonus', 'total_compensation']].corr()
    chart(charts.style(px.imshow(corr, text_auto='.2f', zmin=-1, zmax=1, color_continuous_scale='Teal'), dark))
    st.caption('Total compensation includes base and bonus, so correlations involving it are partly mechanical.')
    segments = df.assign(salary_segment=__import__('pandas').cut(s, bins=5))
    st.dataframe(segments.groupby('salary_segment', observed=True).size().rename('employees').astype(int))
    st.subheader('Year-over-year average salary')
    trend = df.groupby('year', as_index=False).base_salary.mean().sort_values('year')
    trend['growth_pct'] = trend.base_salary.pct_change() * 100
    st.dataframe(trend, hide_index=True, width='stretch')
    with st.expander('Flagged records'):
        st.dataframe(out, hide_index=True, width='stretch')
    with st.expander('Optional salary prediction'):
        st.caption('A model trained on synthetic records. Holdout scores do not establish real-world accuracy.')
        if st.button('Train and evaluate model'):
            from analysis.prediction import train
            with st.spinner('Training model'):
                model, scores, actual, predicted = train(df)
            cards([('Holdout MAE', money(scores['mae'])), ('Holdout R²', f"{scores['r2']:.3f}")])
            import pandas as pd
            result = pd.DataFrame({'actual': actual.to_numpy(), 'predicted': predicted})
            chart(charts.style(px.scatter(result, x='actual', y='predicted'), dark))
            st.dataframe(result.head(30), hide_index=True)
