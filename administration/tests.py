from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse

from customers.models import Customer


class AdminPanelTests(TestCase):
    def setUp(self):
        self.staff = User.objects.create_user('manager', password='safe-password-123', is_staff=True)
        self.customer = User.objects.create_user('customer', password='safe-password-123')

    def test_dashboard_redirects_anonymous_user_to_admin_login(self):
        response = self.client.get(reverse('administration:dashboard'))
        self.assertRedirects(response, f"{reverse('administration:login')}?next={reverse('administration:dashboard')}")

    def test_non_staff_cannot_access_dashboard(self):
        self.client.force_login(self.customer)
        response = self.client.get(reverse('administration:dashboard'))
        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse('administration:login'), response.url)

    def test_staff_can_create_and_view_customer(self):
        self.client.force_login(self.staff)
        create_url = reverse('administration:resource-create', args=['customers'])
        response = self.client.post(create_url, {
            'name': 'Acme Logistics', 'email': 'ops@acme.test', 'phone': '9876543210',
            'company_name': 'Acme', 'address': 'Mumbai', 'is_active': 'on',
        })
        self.assertRedirects(response, reverse('administration:resource-list', args=['customers']))
        self.assertTrue(Customer.objects.filter(email='ops@acme.test').exists())
        self.assertContains(self.client.get(reverse('administration:resource-list', args=['customers'])), 'Acme Logistics')

    def test_staff_management_pages_load(self):
        self.client.force_login(self.staff)
        urls = [
            reverse('administration:dashboard'), reverse('administration:reports'),
            reverse('administration:staff-list'),
        ] + [reverse('administration:resource-list', args=[resource]) for resource in (
            'customers', 'transport-requests', 'quotations', 'bookings', 'shipments',
        )]
        for url in urls:
            with self.subTest(url=url):
                self.assertEqual(self.client.get(url).status_code, 200)
