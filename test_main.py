import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
from main import Calculator, CalculatorUI


class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_valid_floats(self):
        self.assertEqual(self.calculator.add(12.34, 56.78), 69.12)
        self.assertEqual(self.calculator.result, 69.12)

    def test_add_zero_values(self):
        self.assertEqual(self.calculator.add(0.0, 0.0), 0.0)
        self.assertEqual(self.calculator.result, 0.0)

    def test_subtract_valid_subtraction(self):
        self.assertEqual(self.calculator.subtract(10.5, 5.2), 5.3)
        self.assertEqual(self.calculator.result, 5.3)

    def test_subtract_negative_result(self):
        self.assertEqual(self.calculator.subtract(5.0, 12.0), -7.0)
        self.assertEqual(self.calculator.result, -7.0)

    def test_multiply_two_positive_floats(self):
        self.assertEqual(self.calculator.multiply(2.5, 3.0), 7.5)
        self.assertEqual(self.calculator.result, 7.5)

    def test_multiply_one_positive_and_one_negative_float(self):
        self.assertEqual(self.calculator.multiply(2.5, -3.0), -7.5)
        self.assertEqual(self.calculator.result, -7.5)

    def test_divide_valid_division(self):
        self.assertEqual(self.calculator.divide(10.0, 2.0), 5.0)
        self.assertEqual(self.calculator.result, 5.0)

    def test_divide_with_negative_numbers(self):
        self.assertEqual(self.calculator.divide(-10.0, 2.0), -5.0)
        self.assertEqual(self.calculator.result, -5.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.result = 42.0
        self.assertEqual(self.calculator.getResult(), 42.0)

    def test_clear(self):
        self.calculator.result = 10.0
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)


class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.ui.running = False  # Prevent infinite loop during testing

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_exit(self, stdout_mock, input_mock):
        self.ui.start()
        self.assertIn("Goodbye!", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_clear(self, stdout_mock, input_mock):
        self.ui.start()
        self.assertIn("Calculator cleared. Result is 0.0", stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 0.0)

    @patch('builtins.input', side_effect=['1', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_addition(self, stdout_mock, input_mock):
        self.ui.running = True
        self.ui.start()
        self.assertIn("10.0 + 5.0 = 15.0", stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 15.0)

    @patch('builtins.input', side_effect=['2', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtraction(self, stdout_mock, input_mock):
        self.ui.running = True
        self.ui.start()
        self.assertIn("10.0 - 5.0 = 5.0", stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['3', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiplication(self, stdout_mock, input_mock):
        self.ui.running = True
        self.ui.start()
        self.assertIn("10.0 * 5.0 = 50.0", stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 50.0)

    @patch('builtins.input', side_effect=['4', '10', '2', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division(self, stdout_mock, input_mock):
        self.ui.running = True
        self.ui.start()
        self.assertIn("10.0 / 2.0 = 5.0", stdout_mock.getvalue())
        self.assertEqual(self.calculator.getResult(), 5.0)

    @patch('builtins.input', side_effect=['4', '10', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division_by_zero(self, stdout_mock, input_mock):
        self.ui.running = True
        self.ui.start()
        self.assertIn("Error: Cannot divide by zero", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice(self, stdout_mock, input_mock):
        self.ui.running = True
        self.ui.start()
        self.assertIn("Invalid choice. Please try again.", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['1', 'abc', '10', '5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_number_input(self, stdout_mock, input_mock):
        self.ui.running = True
        self.ui.start()
        self.assertIn("Invalid input. Please enter a number.", stdout_mock.getvalue())

    @patch('builtins.input', side_effect=['6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_show_menu(self, stdout_mock, input_mock):
        self.ui.start()
        output = stdout_mock.getvalue()
        self.assertIn("--- Menu ---", output)
        self.assertIn("1. Addition", output)
        self.assertIn("2. Subtraction", output)
        self.assertIn("3. Multiplication", output)
        self.assertIn("4. Division", output)
        self.assertIn("5. Clear", output)
        self.assertIn("6. Exit", output)

    def test_get_number_input_valid(self):
        with patch('builtins.input', return_value='42'):
            result = self.ui.getNumberInput("Enter a number: ")
            self.assertEqual(result, 42.0)

    def test_get_number_input_invalid_then_valid(self):
         with patch('builtins.input', side_effect=['abc', '123']):
            with patch('sys.stdout', new_callable=StringIO) as stdout_mock:
                result = self.ui.getNumberInput("Enter a number: ")
                self.assertEqual(result, 123.0)
                self.assertIn("Invalid input. Please enter a number.", stdout_mock.getvalue())