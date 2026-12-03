from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .models import Entry

User = get_user_model()


class MyLogTests(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(username="alex", password="a-strong-Passw0rd")
        self.other = User.objects.create_user(username="sam", password="a-strong-Passw0rd")

    def test_must_be_logged_in(self):
        response = self.client.get(reverse("logbook:my_log"))
        self.assertRedirects(
            response, reverse("accounts:login") + "?next=" + reverse("logbook:my_log")
        )

    def test_add_entry(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("logbook:my_log"),
            {"title": "Django forms", "what_i_did": "Built the sign up form", "minutes_spent": 45},
        )
        self.assertRedirects(response, reverse("logbook:my_log"))
        entry = Entry.objects.get()
        self.assertEqual(entry.user, self.user)
        self.assertEqual(entry.minutes_spent, 45)

    def test_only_see_my_own_entries(self):
        Entry.objects.create(user=self.user, title="My entry", what_i_did="x")
        Entry.objects.create(user=self.other, title="Sam's entry", what_i_did="y")
        self.client.force_login(self.user)
        response = self.client.get(reverse("logbook:my_log"))
        self.assertContains(response, "My entry")
        self.assertNotContains(response, "Sam&#x27;s entry")
        self.assertNotContains(response, "Sam's entry")

    def test_empty_title_is_rejected(self):
        self.client.force_login(self.user)
        response = self.client.post(
            reverse("logbook:my_log"), {"title": "", "what_i_did": "something"}
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Entry.objects.count(), 0)
