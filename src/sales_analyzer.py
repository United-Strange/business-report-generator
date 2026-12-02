def analyze_sales(valid_rows):
    total_revenue = 0
    total_units_sold = 0
    product_summary = {}
    
    for row in valid_rows:
        product = row["product"]
        quantity = row["quantity"]
        unit_price = row["unit_price"]
        
        revenue = quantity * unit_price
        
        total_revenue += revenue
        total_units_sold += quantity
        
        if product not in product_summary:
            product_summary[product] = {
                "quantity_sold": 0,
                "revenue": 0
                                             
            }
            
        product_summary[product]["quantity_sold"] += quantity
        product_summary[product]["revenue"] += revenue
        
    return total_revenue, total_units_sold, product_summary
        