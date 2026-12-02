from src.excel_reader import load_sales_file
from src.sheet_selector import sheet_selector
from src.worksheet_reader import sheet_reader
from src.data_validator import validator, validate_rows

workbook = load_sales_file("data/input/sales.xlsx")

selected_sheet = sheet_selector(workbook)

headers, data_rows = sheet_reader(selected_sheet)

header_positions = validator(headers)

valid_rows, validation_issues = validate_rows(data_rows, header_positions)

