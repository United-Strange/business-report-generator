from src.excel_reader import load_sales_file
from src.sheet_selector import sheet_selector
from src.worksheet_reader import sheet_reader
from src.data_validator import validator, validate_rows
from src.sales_analyzer import analyze_sales
from src.report_writer import write_report

workbook = load_sales_file("data/input/sales.xlsx")

selected_sheet = sheet_selector(workbook)

headers, data_rows = sheet_reader(selected_sheet)

header_positions = validator(headers)

valid_rows, validation_issues = validate_rows(data_rows, header_positions)

total_revenue, total_units_sold, product_summary = analyze_sales(valid_rows)

write_report(total_revenue, total_units_sold, product_summary, validation_issues)

print("Total Units Sold:", total_units_sold)
print("Total Revenue:", total_revenue)
print("Product Summary:", product_summary)
print("Validation Issues:", validation_issues)