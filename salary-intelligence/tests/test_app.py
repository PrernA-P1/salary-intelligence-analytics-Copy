from streamlit.testing.v1 import AppTest
from config import ROOT

def test_navigation_and_simulator():
    app = AppTest.from_file(str(ROOT / 'app.py'), default_timeout=60).run()
    assert not app.exception
    pages = ['Salary Comparison', 'What-If Simulator', 'Skills Intelligence', 'Company Analysis',
             'Excel Data Explorer', 'SQL Analytics', 'Advanced Statistics', 'Power BI Integration',
             'Reports and Downloads', 'Executive Dashboard']
    for page in pages:
        app.sidebar.radio[0].set_value(page).run()
        assert not app.exception, f'{page}: {app.exception}'
        if page == 'What-If Simulator':
            app.number_input[0].set_value(500000).run()
            assert not app.exception
            assert any('6,00,000' in m.value for m in app.markdown)
        if page == 'SQL Analytics':
            app.button[0].click().run()
            assert not app.exception
