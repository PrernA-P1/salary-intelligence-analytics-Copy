from io import BytesIO
import sqlite3
import pandas as pd
import pytest
from analysis.salary_analysis import simulate, money, filter_records, comparison, metrics
from analysis.statistical_analysis import outlier_bounds
from analysis.skills_analysis import skill_summary
from database.initialize_db import generate_raw, write_database
from database.db_manager import load_records
from utils.data_cleaning import clean_dataset, quality_report
from utils.excel_handler import excel_bytes, read_upload
from utils.report_generator import report_excel, report_pdf
from pages.sql_analytics import execute_query
from sql_queries.catalog import QUERIES

@pytest.fixture(scope='module')
def records():
    return clean_dataset(generate_raw(400))

@pytest.fixture(scope='module')
def db(tmp_path_factory, records):
    path = tmp_path_factory.mktemp('db') / 'test.sqlite3'
    write_database(records, path)
    return path

def test_simulator():
    result = simulate(400000, 20)
    assert result == {'annual': 480000, 'monthly': 40000, 'increase': 80000, 'percentage': 20}
    assert simulate(100, -100)['annual'] == 0
    with pytest.raises(ValueError):
        simulate(100, -101)
    assert money(480000) == '₹4,80,000'

def test_cleaning():
    raw = generate_raw(400)
    q = quality_report(raw)
    assert q['duplicates'] == 10 and q['missing'] > 0 and q['invalid'] > 0
    clean = clean_dataset(raw)
    assert len(clean) == 370
    assert clean.employee_id.is_unique and not clean.isna().any().any()
    assert (clean.total_compensation == clean.base_salary + clean.annual_bonus).all()
    with pytest.raises(ValueError):
        clean_dataset(pd.DataFrame({'bad': [1]}))

def test_database(db, records):
    actual = load_records(db)
    assert len(actual) == len(records)
    assert metrics(actual)['employees'] == len(records)
    with sqlite3.connect(db) as con:
        assert con.execute('PRAGMA foreign_key_check').fetchall() == []
    for query in QUERIES.values():
        assert not execute_query(query, db).empty
    with pytest.raises(sqlite3.Error):
        execute_query('DELETE FROM employees', db)
    assert len(load_records(db)) == len(records)

def test_comparison_and_filters(records):
    company = records.company.iloc[0]
    subset = filter_records(records, {'company': [company]})
    assert set(subset.company) == {company}
    assert len(comparison(subset, 'company')) == 1
    assert len(skill_summary(records)) > 0
    low, high = outlier_bounds(records.base_salary)
    assert low < high

def test_excel_and_reports(records):
    content = excel_bytes({'Data': records})
    stream = BytesIO(content)
    stream.name = 'test.xlsx'
    assert len(read_upload(stream)) == len(records)
    stream = BytesIO(records.to_csv(index=False).encode())
    stream.name = 'test.csv'
    assert len(read_upload(stream)) == len(records)
    assert report_excel(records)[:2] == b'PK'
    assert report_pdf(records)[:4] == b'%PDF'

def test_prediction(records):
    from analysis.prediction import train
    _, scores, actual, predicted = train(records)
    assert len(actual) == len(predicted)
    assert scores['mae'] >= 0
