from django.test import TestCase
from rest_framework.test import APITestCase, APIClient
from rest_framework import status
from django.urls import reverse
from django.contrib.auth.models import User
from testapp.models import Calculator

class ViewTests(APITestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator_url = reverse('calculator') # Use reverse to get URL


    def test_get_endpoint(self):
        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

        response = self.client.get(self.calculator_url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

    def test_post_add_valid(self):
        data = {'operation': 'add', 'num1': 2.5, 'num2': 3.7}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 6.2)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 6.2)


    def test_post_subtract_valid(self):
        data = {'operation': 'subtract', 'num1': 10.5, 'num2': 5.2}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.3)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 5.3)

    def test_post_multiply_valid(self):
        data = {'operation': 'multiply', 'num1': 2.5, 'num2': 4.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 10.0)

    def test_post_divide_valid(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 5.0)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 5.0)


    def test_post_add_positive_and_negative(self):
        data = {'operation': 'add', 'num1': 5.0, 'num2': -2.5}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 2.5)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 2.5)


    def test_post_add_invalid_input_type(self):
        data = {'operation': 'add', 'num1': 'abc', 'num2': 3.5}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0) # Ensure value wasn't changed


    def test_post_add_exceeding_max_input(self):
        import sys
        data = {'operation': 'add', 'num1': sys.float_info.max * 2, 'num2': 1.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0)

    def test_post_subtract_negative_from_positive(self):
        data = {'operation': 'subtract', 'num1': 10.0, 'num2': -5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 15.0)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 15.0)

    def test_post_subtract_invalid_operand1(self):
        data = {'operation': 'subtract', 'num1': 'abc', 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0)

    def test_post_subtract_missing_operand2(self):
        data = {'operation': 'subtract', 'num1': 10.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0)

    def test_post_multiply_invalid_input(self):
        data = {'operation': 'multiply', 'num1': 'abc', 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0)

    def test_post_divide_by_zero(self):
        data = {'operation': 'divide', 'num1': 10.0, 'num2': 0.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0)

    def test_post_divide_invalid_input(self):
        data = {'operation': 'divide', 'num1': 'abc', 'num2': 2.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0)

    def test_post_clear(self):
        data = {'operation': 'add', 'num1': 5.0, 'num2': 5.0}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 10.0)

        data = {'operation': 'clear'}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 0.0)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 0.0)


    def test_post_add_with_precision(self):
        data = {'operation': 'add', 'num1': 1.00000001, 'num2': 2.00000002}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 3.00000003)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 3.00000003)

    def test_post_multiply_with_precision(self):
        data = {'operation': 'multiply', 'num1': 1.1, 'num2': 2.2}
        response = self.client.post(self.calculator_url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['result'], 2.42)

        calculator = Calculator.objects.first()
        self.assertEqual(calculator.result, 2.42)