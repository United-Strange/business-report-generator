from src.sales_analyzer import analyze_sales
from unittest import TestCase


class Test_analyze_sales(TestCase):
    def test_analyze(self):
        
        
        valid_rows = [
            {"product": "Laptop", "quantity": 2, "unit_price": 500},
            {"product": "Mouse", "quantity": 3, "unit_price": 20},
            {"product": "Monitor", "quantity": 1, "unit_price": 150}
                ]
        
        total_revenue, total_units_sold, product_summary = analyze_sales(valid_rows)
        expected_product_summary = {
            "Laptop": {
                "quantity_sold": 2,
                "revenue": 1000
            },
            "Mouse": {
                "quantity_sold": 3,
                "revenue": 60
            },
            "Monitor": {
                "quantity_sold": 1,
                "revenue": 150
            }
            }

        self.assertEqual(total_revenue, 1210)
        self.assertEqual(total_units_sold, 6)
        self.assertEqual(expected_product_summary, product_summary)