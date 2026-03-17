import unittest
from calculator import Calculator

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.cal = Calculator()

    def tearDown(self):
        del self.cal

    def test_Add_positiveValues(self):
        self.assertEqual(self.cal.Add(2,3), 5)

    def test_subtract_positiveValues(self):
        self.assertEqual(self.cal.Subtract(2, 3), -1)

    def test_divide_positiveNumber(self):
        self.assertEqual(self.cal.Divide(1,2), 0.5)

    def test_multiply_positiveValue(self):
        self.assertEqual(self.cal.Multiply(2,3), 6)

