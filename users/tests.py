from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AccountTests(TestCase):
    def test_register_and_logout(self):
        response = self.client.post(reverse("register"), {
            "username": "newfan", "password1": "Movies_are_great!26", "password2": "Movies_are_great!26"
        })
        self.assertRedirects(response, reverse("home"))
        self.assertTrue(get_user_model().objects.filter(username="newfan").exists())
        self.assertIn("_auth_user_id", self.client.session)
        self.assertRedirects(self.client.post(reverse("logout")), reverse("home"))
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_login(self):
        get_user_model().objects.create_user(username="fan", password="example-password!")
        self.assertRedirects(self.client.post(reverse("login"), {
            "username": "fan", "password": "example-password!"
        }), reverse("home"))
