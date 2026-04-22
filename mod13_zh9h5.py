import unittest


symbol = input("Symbol: ")
chart_type = input("Chart Type: (a for bar, b for line): ")
time_series = input("Time Series: (a for intraday, b for daily, c for weekly, d for monthly): ")
start_date = input("Start Date: ")
end_date = input("End Date: ")
class Unittest(unittest.TestCase):
    def test_symbol(self):
        self.assertTrue(symbol.isupper(), "symbol should be uppercase")
        self.assertTrue(symbol.isalpha(), "symbol should be alphabetic")
        self.assertTrue(1 <= len(symbol) <= 7, "Symbol should be between 1-7 characters long")
    def test_chart_type(self):
        self.assertIn(chart_type, ['a', 'b', 'A', 'B'], "a(bar) and b(line) are the only valid options, choose one or the other")
    def test_time_series(self):
        self.assertIn(time_series, ['a', 'b', 'c', 'd', 'A', 'B', 'C', 'D'], "Must choose one a, b, c, or d")
    def test_start_date(self):
        self.assertRegex(start_date, f'\d{{4}}-\d{{2}}-\d{{2}}', "Start date must be in the format YYYY-MM-DD")
    def test_end_date(self):
        self.assertRegex(end_date, f'\d{{4}}-\d{{2}}-\d{{2}}', "End date must be in the format YYYY-MM-DD")
if __name__ == '__main__':
    unittest.main()