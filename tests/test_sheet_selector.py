from unittest.mock import patch
from src.sheet_selector import sheet_selector
from unittest import TestCase
from openpyxl import Workbook

class TestSheetSelector(TestCase):
    @patch("builtins.input", return_value = "2")
    def test_sheet_selector(self, mock_input):
        workbook = Workbook()
        worksheet = workbook.active
        worksheet.title = "Sales"
        workbook.create_sheet("Products")
        workbook.create_sheet("Customers")
        selected_sheet = sheet_selector(workbook)
        self.assertIs(selected_sheet, workbook["Products"])