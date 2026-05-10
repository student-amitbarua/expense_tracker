from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from expenses.models import Expense
import decimal

class ExpenseAPITests(APITestCase):
    def test_create_expense(self):
        url = reverse('create_expense')
        data = {
            'title': 'Test Groceries',
            'amount': '50.25',
            'category': 'Food',
            'date': '2026-05-09'
        }
        response = self.client.post(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(Expense.objects.count(), 1)
        self.assertEqual(Expense.objects.get().title, 'Test Groceries')

    def test_get_expenses(self):
        Expense.objects.create(title='Lunch', amount='15.00', category='Food', date='2026-05-09')
        url = reverse('get_expenses')
        response = self.client.get(url, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], 'Lunch')

    def test_update_expense(self):
        expense = Expense.objects.create(title='Old Title', amount='10.00', category='Misc', date='2026-05-09')
        url = reverse('update_expense', args=[expense.pk])
        data = {
            'title': 'New Title',
            'amount': '20.00',
            'category': 'Misc',
            'date': '2026-05-09'
        }
        response = self.client.put(url, data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(Expense.objects.get().title, 'New Title')
        self.assertEqual(Expense.objects.get().amount, decimal.Decimal('20.00'))

    def test_delete_expense(self):
        expense = Expense.objects.create(title='To be deleted', amount='5.00', category='Misc', date='2026-05-09')
        url = reverse('delete_expense', args=[expense.pk])
        response = self.client.delete(url)
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        self.assertEqual(Expense.objects.count(), 0)

    def test_get_expenses_with_category_filter(self):
        Expense.objects.create(title='Lunch', amount='15.00', category='Food', date='2026-05-09')
        Expense.objects.create(title='Taxi', amount='25.00', category='Transport', date='2026-05-09')
        url = reverse('get_expenses')
        response = self.client.get(url, {'category': 'Food'}, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['category'], 'Food')
