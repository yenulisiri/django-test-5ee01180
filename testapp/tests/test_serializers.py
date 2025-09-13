from django.test import TestCase
from rest_framework.test import APITestCase
from django.contrib.auth.models import User
from testapp.models import Calculator
from testapp.serializers import CalculatorSerializer

class SerializerTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='testuser',
            email='test@example.com',
            password='testpass123'
        )
        self.calculator = Calculator.objects.create(result=10.0)
        self.valid_data = {'result': 25.5}
        self.invalid_data = {'result': 'abc'}

    def test_serializer_valid_data(self):
        serializer = CalculatorSerializer(data=self.valid_data)
        self.assertTrue(serializer.is_valid())
        serializer.save() # Save to ensure no issues during actual saving
        calculator = Calculator.objects.get(result=25.5)
        self.assertEqual(calculator.result, 25.5)


    def test_serializer_invalid_data(self):
        serializer = CalculatorSerializer(data=self.invalid_data)
        self.assertFalse(serializer.is_valid())
        self.assertIn('result', serializer.errors)