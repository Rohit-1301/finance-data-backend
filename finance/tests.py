from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from users.models import User, RoleChoice
from finance.models import FinancialRecord, TransactionType

class FinanceAPITestCase(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.admin = User.objects.create_user(email='admin@test.com', name='Admin', password='pass', role=RoleChoice.ADMIN)
        self.analyst = User.objects.create_user(email='analyst@test.com', name='Analyst', password='pass', role=RoleChoice.ANALYST)
        self.viewer = User.objects.create_user(email='viewer@test.com', name='Viewer', password='pass', role=RoleChoice.VIEWER)

        self.record1 = FinancialRecord.objects.create(
            amount=100.00, type=TransactionType.INCOME, category='Salary', date='2026-04-01', created_by=self.admin
        )
        self.record2 = FinancialRecord.objects.create(
            amount=50.00, type=TransactionType.EXPENSE, category='Food', date='2026-04-02', created_by=self.admin
        )

    def test_viewer_can_list_records(self):
        self.client.force_authenticate(user=self.viewer)
        response = self.client.get(reverse('records-list'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Assuming pagination is active, default DRF includes 'results', otherwise length check over list.
        self.assertEqual(len(response.data['results']), 2)

    def test_viewer_cannot_create_record(self):
        self.client.force_authenticate(user=self.viewer)
        data = {'amount': 150, 'type': 'Income', 'category': 'Bonus', 'date': '2026-04-03'}
        response = self.client.post(reverse('records-list'), data)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_admin_can_create_record(self):
        self.client.force_authenticate(user=self.admin)
        data = {'amount': 150, 'type': 'Income', 'category': 'Bonus', 'date': '2026-04-03'}
        response = self.client.post(reverse('records-list'), data)
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(FinancialRecord.objects.count(), 3)

    def test_analyst_can_view_summary(self):
        self.client.force_authenticate(user=self.analyst)
        response = self.client.get(reverse('dashboard_summary'))
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['total_income'], 100.00)
        self.assertEqual(response.data['total_expense'], 50.00)
        self.assertEqual(response.data['net_balance'], 50.00)

    def test_viewer_cannot_view_summary(self):
        self.client.force_authenticate(user=self.viewer)
        response = self.client.get(reverse('dashboard_summary'))
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)

    def test_amount_validation(self):
        self.client.force_authenticate(user=self.admin)
        data = {'amount': -50, 'type': 'Expense', 'category': 'Food', 'date': '2026-04-03'}
        response = self.client.post(reverse('records-list'), data)
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('amount', response.data['details'])
