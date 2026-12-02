from openpyxl import Workbook

def write_report(total_revenue, total_units_sold, product_summary, validation_issues):
    workbook = Workbook()
    
    summary_sheet = workbook.active
    summary_sheet.title = "Summary"
    
    product_sheet = workbook.create_sheet("Product Analysis")
    issues_sheet = workbook.create_sheet("Validation Issues")
    
    product_sheet.append([
        "Product",
        "Quantity Sold",
        "Revenue"
    
    ])
    
    for product, details in product_summary.items():
        product_sheet.append([
            product,
            details["quantity_sold"],
            details["revenue"]

        ])
        
    issues_sheet.append([
        "Row Number",
        "Field",
        "Value",
        "Message"
    ])
    
    for issue in validation_issues:
        issues_sheet.append([
            issue["row_number"],
            issue["field"],
            str(issue["value"]),
            issue["message"]

        ])
        
    summary_sheet.append([
        "Total Revenue",
        "Total Units Sold"
        
        ])
    summary_sheet.append([
        total_revenue,
        total_units_sold
        ])
    workbook.save("output/sales_report.xlsx")