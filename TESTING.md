# Verification

The Windows build was tested with Python 3.14.3.

## Automated checks

`python -m pytest -q` passed 7 tests. These cover data cleaning, database integrity and all bundled SQL examples, read-only query behavior, filters and comparisons, salary calculations, Excel and PDF generation, prediction evaluation, and navigation through all ten pages.

## Running application

The Streamlit application was started locally and checked in Chromium. The dashboard rendered eight Plotly charts. Selecting a year updated the displayed employee count. The company comparison page rendered. Changing the simulator salary recalculated the annual result. An XLSX upload was previewed and exported as a cleaned workbook. A SQL query returned results.

The screenshots in `screenshots/` were captured from this running application.

Power BI Desktop was not available for verification. The delivered Power BI package contains CSV tables, relationships, DAX measures, theme and setup instructions.
