# Business Report Generator

A Python application that reads sales data from Excel workbooks, validates and analyzes the data, and generates structured business reports in Excel format.

## Features

- Load sales data from Excel workbooks.
- Select a worksheet for analysis.
- Validate required headers and input data.
- Detect and exclude invalid rows.
- Detect and exclude exact duplicate rows.
- Calculate total revenue and total units sold.
- Analyze sales quantity and revenue for each product.
- Generate an Excel report with separate worksheets.

## Generated Report

The application generates `output/sales_report.xlsx`, containing three worksheets:

- **Summary:** Total revenue and total units sold.
- **Product Analysis:** Quantity sold and revenue for each product.
- **Validation Issues:** Details of invalid and duplicate rows.

## Requirements

- Python 3
- OpenPyXL

## Installation

Clone the repository:

```bash
git clone https://github.com/United-Strange/business-report-generator.git
cd business-report-generator
```

Create and activate a virtual environment:

```bash
python -m venv .venv
```

On Windows Git Bash:

```bash
source .venv/Scripts/activate
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

1. Place your Excel input file at:

   `data/input/sales.xlsx`

2. Make sure the workbook contains the required columns:

   - `order_id`
   - `product`
   - `quantity`
   - `unit_price`

3. Make sure the `output` directory exists.

4. Run the application:

```bash
python -m src.main
```

5. Select the worksheet you want to analyze.

The generated report will be saved at:

`output/sales_report.xlsx`

## Running Tests

Run the automated tests with:

```bash
python -m unittest discover -s tests -v
```

The current test suite covers Excel file loading, worksheet selection, and sales analysis.

## Technologies

- Python
- OpenPyXL
- unittest
- Git and GitHub

## Project Status

**Version 1.0 — Core functionality completed.**

Future improvements may include additional test coverage, improved error handling, and report formatting.
