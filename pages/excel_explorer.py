import streamlit as st
from config import COLUMNS
from utils.excel_handler import read_upload, excel_bytes
from utils.data_cleaning import quality_report, clean_dataset
from pages.common import heading, cards

def render(df, dark):
    heading('DATA WORKSPACE / IMPORT', 'Excel data explorer',
            'Upload a salary workbook or CSV. Original uploads remain unchanged.')
    file = st.file_uploader('Choose .xlsx or .csv', type=['xlsx', 'csv'])
    if file is None:
        st.caption('Using the bundled synthetic dataset for preview and export.')
        data = df.copy()
    else:
        try:
            data = read_upload(file)
        except Exception as exc:
            st.error(f'Could not read file: {exc}')
            return
    q = quality_report(data)
    cards([('Records', str(q['records'])), ('Missing cells', str(q['missing'])),
           ('Duplicate rows', str(q['duplicates'])), ('Invalid values', str(q['invalid'])),
           ('Completeness', f"{q['completeness']:.1f}%")])
    st.dataframe(data.head(100), width='stretch', hide_index=True)
    missing = sorted(set(COLUMNS) - set(data.columns))
    if missing:
        st.warning('Missing required columns: ' + ', '.join(missing))
        return
    method = st.selectbox('Missing value handling', ['Drop incomplete rows', 'Fill experience and bonus with median'])
    cleaned = clean_dataset(data, 'drop' if method.startswith('Drop') else 'median')
    st.caption(f'{len(cleaned):,} valid rows after cleaning. Duplicate employee IDs retain the first row.')
    if cleaned.empty:
        st.warning('No valid rows remain after cleaning.')
        return
    col = st.selectbox('Filter column', ['None'] + COLUMNS)
    filtered = cleaned
    if col != 'None':
        values = st.multiselect('Allowed values', cleaned[col].unique().tolist())
        if values:
            filtered = filtered[filtered[col].isin(values)]
    sort = st.selectbox('Sort by', COLUMNS)
    descending = st.checkbox('Descending')
    filtered = filtered.sort_values(sort, ascending=not descending)
    st.dataframe(filtered.head(100), width='stretch', hide_index=True)
    st.download_button('Download cleaned Excel', excel_bytes({'Cleaned': filtered}), 'cleaned_salary.xlsx')
    st.download_button('Download filtered CSV', filtered.to_csv(index=False), 'filtered_salary.csv', 'text/csv')
