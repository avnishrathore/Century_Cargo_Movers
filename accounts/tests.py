from django.test import TestCase
from django.contrib.auth.models import User
from django.urls import reverse

from customers.models import Customer
from transport_requests.models import TransportRequest

class CustomerAuthenticationTests(TestCase):
    def test_registration_creates_database_user_and_customer_profile(self):
        response = self.client.post(reverse('register'), {
            'name': 'Riya Sharma', 'email': 'riya@example.com', 'phone': '9876543210',
            'company_name': 'Riya Traders', 'password1': 'SafePassword123!', 'password2': 'SafePassword123!',
        })
        self.assertRedirects(response, reverse('home'))
        user = User.objects.get(email='riya@example.com')
        self.assertTrue(user.check_password('SafePassword123!'))
        self.assertEqual(Customer.objects.get(user=user).phone, '9876543210')

    def test_customer_can_login_with_email_and_password(self):
        User.objects.create_user(username='riya@example.com', email='riya@example.com', password='SafePassword123!')
        response = self.client.post(reverse('login'), {'username': 'riya@example.com', 'password': 'SafePassword123!'})
        self.assertRedirects(response, reverse('home'))

    def test_logged_in_customer_can_submit_air_freight_request(self):
        user = User.objects.create_user(username='riya@example.com', email='riya@example.com', password='SafePassword123!')
        Customer.objects.create(user=user, name='Riya Sharma', email=user.email, phone='9876543210')
        self.client.force_login(user)
        response = self.client.post(reverse('book-cargo'), {
            'transport_mode': 'air', 'pickup_location': 'Mumbai Airport',
            'delivery_location': 'Delhi Airport', 'cargo_description': '10 kg documents',
            'requested_date': '2027-01-10',
        })
        self.assertRedirects(response, reverse('book-cargo'))
        self.assertTrue(TransportRequest.objects.filter(customer__user=user, transport_mode='air').exists())
        self.assertTrue(user.customer_profile.bookings.filter(status='confirmed').exists())
