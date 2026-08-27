from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse


class AccountViewTests(TestCase):
    def test_login_page_contains_working_form_and_signup_link(self):
        response = self.client.get(reverse("account:login"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="username"')
        self.assertContains(response, reverse("account:signup"))

    def test_signup_page_contains_working_form_and_login_link(self):
        response = self.client.get(reverse("account:signup"))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'name="username"')
        self.assertContains(response, 'name="password1"')
        self.assertContains(response, 'name="password2"')
        self.assertContains(response, reverse("account:login"))

    def test_signup_creates_and_logs_in_user(self):
        response = self.client.post(reverse("account:signup"), {
            "username": "new_user",
            "password1": "A-secure-password-123",
            "password2": "A-secure-password-123",
        })
        user = get_user_model().objects.get(username="new_user")
        self.assertRedirects(response, reverse(
            "anime_log:user_home", kwargs={"user_id": user.pk}
        ))
        self.assertEqual(self.client.session["_auth_user_id"], str(user.pk))

    def test_login_authenticates_user(self):
        user = get_user_model().objects.create_user(
            username="existing_user", password="A-secure-password-123"
        )
        response = self.client.post(reverse("account:login"), {
            "username": user.username,
            "password": "A-secure-password-123",
        })
        self.assertRedirects(response, reverse(
            "anime_log:user_home", kwargs={"user_id": user.pk}
        ))
        self.assertEqual(self.client.session["_auth_user_id"], str(user.pk))

    def test_logout_requires_post_and_ends_session(self):
        user = get_user_model().objects.create_user(username="logout-user")
        self.client.force_login(user)
        url = reverse("account:logout")
        self.assertEqual(self.client.get(url).status_code, 405)
        response = self.client.post(url)
        self.assertRedirects(response, reverse("account:login"))
        self.assertNotIn("_auth_user_id", self.client.session)
