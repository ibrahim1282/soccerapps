from django.test import TestCase, Client
from django.urls import reverse
from .models import User, Player

class AuthTests(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(username='testuser', password='testpass', role='player')

    def test_login(self):
        response = self.client.post(reverse('login'), {'username': 'testuser', 'password': 'testpass'})
        self.assertEqual(response.status_code, 302)  # Redirect to dashboard

class ModelTests(TestCase):
    def test_player_creation(self):
        user = User.objects.create_user(username='player', password='pass', role='player')
        self.assertTrue(hasattr(user, 'player_profile'))

# Add more tests for views, forms