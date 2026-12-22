from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import pandas as pd
from analysis.salary_analysis import comparison, metrics
from utils.excel_handler import excel_bytes

def summary_frame(df):
    m = metrics(df)
    return pd.DataFrame([{'metric': k, 'value': v} for k, v in m.items()])

def report_excel(df):
    return excel_bytes({'Executive summary': summary_frame(df),
                        'Company comparison': comparison(df, 'company'),
                        'Role comparison': comparison(df, 'job_title'), 'Records': df})

def report_pdf(df):
    buffer = BytesIO()
    c = canvas.Canvas(buffer, pagesize=A4)
    w, h = A4
    c.setFillColor(colors.HexColor('#123A43'))
    c.rect(0, h-115, w, 115, fill=1, stroke=0)
    c.setFillColor(colors.white)
    c.setFont('Helvetica-Bold', 20)
    c.drawString(36, h-49, 'Salary intelligence | Executive report')
    c.setFont('Helvetica', 10)
    c.drawString(36, h-73, 'Synthetic data - illustrative analysis only')
    m = metrics(df)
    c.setFillColor(colors.HexColor('#123A43'))
    y = h-145
    for label, value in [('Employees', f"{m['employees']:,}"), ('Companies', str(m['companies'])),
                         ('Average base (INR)', f"{m['average']:,.0f}"),
                         ('Median base (INR)', f"{m['median']:,.0f}"),
                         ('Average bonus (INR)', f"{m['bonus']:,.0f}")]:
        c.setFont('Helvetica', 11)
        c.drawString(36, y, label)
        c.drawRightString(w-36, y, value)
        y -= 22
    summary = comparison(df, 'job_title').sort_values('average_salary', ascending=False)
    y -= 20
    c.setFont('Helvetica-Bold', 13)
    c.drawString(36, y, 'Average base salary by role')
    y -= 23
    maximum = summary.average_salary.max()
    for row in summary.head(10).itertuples():
        c.setFont('Helvetica', 9)
        c.drawString(36, y, row.job_title)
        c.setFillColor(colors.HexColor('#247C89'))
        c.rect(165, y-2, 230 * row.average_salary / maximum, 10, fill=1, stroke=0)
        c.setFillColor(colors.HexColor('#123A43'))
        c.drawRightString(w-36, y, f'{row.average_salary:,.0f}')
        y -= 21
    y -= 20
    c.setFont('Helvetica-Bold', 11)
    c.drawString(36, y, 'Interpretation')
    c.setFont('Helvetica', 9)
    c.drawString(36, y-17, 'Compare like-for-like roles and locations before making compensation decisions.')
    c.drawString(36, y-31, 'Synthetic values do not establish real market pay levels.')
    c.showPage()
    c.save()
    return buffer.getvalue()
