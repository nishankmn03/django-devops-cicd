from django.test import TestCase


class DashboardTests(TestCase):

    def test_home_page(self):
        response = self.client.get('/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()['status'],
            'Running Successfully'
        )

    def test_health_check(self):
        response = self.client.get('/health/')

        self.assertEqual(response.status_code, 200)
        self.assertEqual(
            response.json()['status'],
            'healthy'
        )

    def test_database_connection(self):
        response = self.client.get('/health/')

        self.assertEqual(
            response.json()['database'],
            'connected'
        )
