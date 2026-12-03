from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

User = get_user_model()


class AccountTests(TestCase):
    def test_signup_creates_user_and_logs_them_in(self):
        response = self.client.post(
            reverse("accounts:signup"),
            {
                "username": "alex",
                "password1": "a-strong-Passw0rd",
                "password2": "a-strong-Passw0rd",
            },
        )
        self.assertRedirects(response, reverse("core:home"))
        self.assertTrue(User.objects.filter(username="alex").exists())
        home = self.client.get(reverse("core:home"))
        self.assertContains(home, "Hi, alex")

    def test_login_and_logout(self):
        User.objects.create_user(username="sam", password="a-strong-Passw0rd")
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "sam", "password": "a-strong-Passw0rd"},
        )
        self.assertRedirects(response, reverse("core:home"))

        response = self.client.post(reverse("accounts:logout"))
        self.assertRedirects(response, reverse("core:home"))
        home = self.client.get(reverse("core:home"))
        self.assertContains(home, "Log in")

    def test_wrong_password_does_not_log_in(self):
        User.objects.create_user(username="sam", password="a-strong-Passw0rd")
        response = self.client.post(
            reverse("accounts:login"),
            {"username": "sam", "password": "wrong"},
        )
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, "Hi, sam")
