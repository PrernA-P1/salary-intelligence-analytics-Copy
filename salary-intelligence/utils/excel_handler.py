from io import BytesIO
import pandas as pd
from utils.data_cleaning import normalize_columns

def read_upload(file):
    if file.name.lower().endswith('.xlsx'):
        return normalize_columns(pd.read_excel(file, engine='openpyxl'))
    if file.name.lower().endswith('.csv'):
        return normalize_columns(pd.read_csv(file))
    raise ValueError('Please upload an .xlsx or .csv file.')

def excel_bytes(sheets):
    buffer = BytesIO()
    with pd.ExcelWriter(buffer, engine='openpyxl') as writer:
        for name, df in sheets.items():
            df.to_excel(writer, sheet_name=name[:31], index=False)
            ws = writer.sheets[name[:31]]
            ws.freeze_panes = 'A2'
            ws.auto_filter.ref = ws.dimensions
    return buffer.getvalue()
