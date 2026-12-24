from django.test import TestCase
from django.urls import reverse


class CoreRouteTests(TestCase):
    def test_public_pages_are_available(self):
        for route_name in ('home', 'about', 'service', 'contact', 'quote', 'track'):
            with self.subTest(route_name=route_name):
                response = self.client.get(reverse(route_name))
                self.assertEqual(response.status_code, 200)

    def test_unknown_route_returns_custom_404(self):
        response = self.client.get('/not-a-real-page/')
        self.assertEqual(response.status_code, 404)

    def test_initialized_module_routes_are_available(self):
        for route_name in (
            'accounts:index', 'customers:index', 'transport_requests:index',
            'quotations:index', 'bookings:index', 'shipments:index',
            'administration:index',
        ):
            with self.subTest(route_name=route_name):
                response = self.client.get(reverse(route_name))
                self.assertEqual(response.status_code, 200)

# Create your tests here.
