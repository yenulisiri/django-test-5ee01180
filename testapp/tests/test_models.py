from django.test import TestCase
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from testapp.models import Calculator

class ModelTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )

    def test_calculator_creation(self):
        calculator = Calculator.objects.create()
        self.assertEqual(calculator.result, 0.0)

    def test_add_method(self):
        calculator = Calculator.objects.create()
        result = calculator.add(2.5, 3.7)
        self.assertEqual(result, 6.2)

    def test_subtract_method(self):
        calculator = Calculator.objects.create()
        result = calculator.subtract(10.5, 5.2)
        self.assertEqual(result, 5.3)

    def test_multiply_method(self):
        calculator = Calculator.objects.create()
        result = calculator.multiply(2.5, 4.0)
        self.assertEqual(result, 10.0)

    def test_divide_method(self):
        calculator = Calculator.objects.create()
        result = calculator.divide(10.0, 2.0)
        self.assertEqual(result, 5.0)

    def test_divide_by_zero(self):
        calculator = Calculator.objects.create()
        with self.assertRaises(ValueError) as context:
            calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero.")

    def test_get_result_method(self):
        calculator = Calculator.objects.create(result=7.5)
        self.assertEqual(calculator.get_result(), 7.5)

    def test_clear_method(self):
        calculator = Calculator.objects.create(result=7.5)
        calculator.clear()
        self.assertEqual(calculator.result, 0.0)