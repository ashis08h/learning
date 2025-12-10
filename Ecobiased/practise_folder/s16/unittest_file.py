import unittest


def add_number(a, b):
    return a+b


class TestAdditionNumber(unittest.TestCase):

    def test_positive_number(self):
        self.assertEqual(add_number(2, 3), 5)

    def test_negative_number(self):
        self.assertEqual(add_number(-2, -3), -5)

    def test_mixed_number(self):
        self.assertEqual(add_number(-3, 2), -1)


# if __name__ == '__main__':
#     unittest.main()


class Calculator:

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ValueError("Can not divide by zero")
        return a/b


class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calculator_obj = Calculator()

    def test_multiplication(self):
        self.assertEqual(self.calculator_obj.multiply(2, 3), 6)

    def test_divide(self):
        self.assertEqual(self.calculator_obj.divide(4, 2), 2)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator_obj.divide(4, 0)

if __name__ == '__main__':
    unittest.main()
