import plotly.express as px

COLORS = ['#247C89', '#58AFA5', '#F2AD62', '#6689C5', '#9875B8']

def style(fig, dark=False):
    fig.update_layout(template='plotly_dark' if dark else 'plotly_white',
                      colorway=COLORS, margin=dict(l=12, r=12, t=22, b=12),
                      height=360, legend_title_text='', hovermode='closest')
    return fig

def bar(df, x, y, dark=False, color=None):
    return style(px.bar(df, x=x, y=y, color=color, color_discrete_sequence=COLORS), dark)

def histogram(df, dark=False):
    return style(px.histogram(df, x='base_salary', nbins=35, color_discrete_sequence=COLORS), dark)

def scatter(df, dark=False):
    return style(px.scatter(df, x='experience_years', y='base_salary', color='job_title',
                            opacity=.55, color_discrete_sequence=COLORS), dark)
