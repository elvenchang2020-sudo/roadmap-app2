from datetime import date, datetime

from django.contrib.auth import get_user_model
from django.contrib.messages import get_messages
from django.test import Client, SimpleTestCase, TestCase, override_settings
from django.urls import reverse
from django.utils import timezone

from .models import Anime, Episode, ViewingHistory


class AnimeLogUrlTests(SimpleTestCase):
    def test_home_page_requires_login(self):
        response = self.client.get(reverse("anime_log:home"))

        self.assertEqual(response.status_code, 302)
        self.assertIn(reverse("account:login"), response.url)


class AnimeSearchTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.anime = Anime.objects.create(
            title="Fullmetal Alchemist",
            season=1,
            synopsis="Two brothers search for the Philosopher's Stone.",
            poster_url="https://example.com/poster.jpg",
        )
        Episode.objects.create(anime=cls.anime, number=1, duration=24)
        Episode.objects.create(anime=cls.anime, number=2, duration=24)
        cls.other_anime = Anime.objects.create(
            title="Frieren",
            season=1,
            synopsis="A journey after the adventure.",
        )

    def search(self, query=None):
        url = reverse("anime_log:search_result")
        return self.client.get(url, {} if query is None else {"q": query})

    def test_missing_and_blank_query_show_search_prompt_without_results(self):
        for query in (None, "   "):
            with self.subTest(query=query):
                response = self.search(query)
                self.assertEqual(response.status_code, 200)
                self.assertContains(
                    response, "Please enter an anime title to search."
                )
                self.assertNotContains(response, self.anime.title)

    def test_search_supports_exact_partial_and_case_insensitive_matches(self):
        for query in ("Fullmetal Alchemist", "metal", "fULLMETAL"):
            with self.subTest(query=query):
                response = self.search(query)
                self.assertContains(response, self.anime.title)
                self.assertNotContains(response, self.other_anime.title)

    def test_search_matches_a_later_word_in_title(self):
        titan = Anime.objects.create(title="Attack on Titan", season=1)
        response = self.search("Titan")
        self.assertContains(response, titan.title)

    def test_query_is_trimmed_and_retained(self):
        response = self.search("  metal  ")

        self.assertEqual(response.context["query"], "metal")
        self.assertContains(response, 'value="metal"')

    def test_no_match_has_message_and_returns_200(self):
        response = self.search("unknown")

        self.assertEqual(response.status_code, 200)
        self.assertContains(
            response, "No anime found. Please try another keyword."
        )

    def test_result_displays_model_data_and_detail_link(self):
        response = self.search("Fullmetal")

        self.assertContains(response, "Season 1, 2 Episodes")
        self.assertContains(response, self.anime.synopsis, html=True)
        self.assertContains(response, self.anime.poster_url)
        self.assertContains(
            response,
            reverse("anime_log:anime_detail", kwargs={"id": self.anime.id}),
        )

    def test_missing_poster_uses_placeholder(self):
        response = self.search("Frieren")

        self.assertContains(response, "Poster")

    def test_search_and_home_links_use_named_urls(self):
        response = self.search()

        self.assertContains(response, reverse("anime_log:home"))
        self.assertContains(response, reverse("anime_log:search_result"))

        user = get_user_model().objects.create_user(username="home-link-user")
        self.client.force_login(user)
        home_response = self.client.get(reverse(
            "anime_log:user_home", kwargs={"user_id": user.pk}
        ))
        self.assertContains(home_response, reverse("anime_log:search_result"))


class UserHomeTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user(username="viewer")
        cls.other_user = get_user_model().objects.create_user(username="other")
        cls.anime = Anime.objects.create(title="Attack on Titan", season=1)
        cls.episode = Episode.objects.create(anime=cls.anime, number=3, duration=24)
        cls.history = ViewingHistory.objects.create(
            user=cls.user,
            episode=cls.episode,
            watched_at=timezone.make_aware(datetime(2026, 8, 20)),
        )

    def setUp(self):
        self.client.force_login(self.user)
        self.url = reverse("anime_log:user_home", kwargs={"user_id": self.user.pk})

    def test_root_redirects_to_user_id_url_and_home_displays_real_data(self):
        self.assertRedirects(self.client.get(reverse("anime_log:home")), self.url)
        response = self.client.get(self.url)
        self.assertContains(response, self.user.username)
        self.assertContains(response, self.anime.title)
        self.assertContains(response, "24 mins")

    def test_other_users_home_is_not_accessible(self):
        response = self.client.get(reverse(
            "anime_log:user_home", kwargs={"user_id": self.other_user.pk}
        ))
        self.assertEqual(response.status_code, 404)

    def test_edit_and_delete_only_affect_current_users_history(self):
        edit_url = reverse(
            "anime_log:edit_viewing_history", kwargs={"history_id": self.history.pk}
        )
        response = self.client.post(edit_url, {"watched_date": "2026-08-25"})
        self.assertRedirects(response, self.url)
        self.history.refresh_from_db()
        self.assertEqual(timezone.localtime(self.history.watched_at).date(), date(2026, 8, 25))

        other_history = ViewingHistory.objects.create(
            user=self.other_user, episode=self.episode
        )
        forbidden_delete = reverse(
            "anime_log:delete_viewing_history",
            kwargs={"history_id": other_history.pk},
        )
        self.assertEqual(self.client.post(forbidden_delete).status_code, 404)
        self.assertTrue(ViewingHistory.objects.filter(pk=other_history.pk).exists())

        delete_url = reverse(
            "anime_log:delete_viewing_history", kwargs={"history_id": self.history.pk}
        )
        self.assertRedirects(self.client.post(delete_url), self.url)
        self.assertFalse(ViewingHistory.objects.filter(pk=self.history.pk).exists())


class AddViewingHistoryTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user(
            username="viewer", password="test-password-123"
        )
        cls.other_user = get_user_model().objects.create_user(
            username="someone-else", password="test-password-123"
        )
        cls.anime = Anime.objects.create(
            title="Test Anime", season=2, poster_url="https://example.com/a.jpg"
        )
        cls.episode_1 = Episode.objects.create(
            anime=cls.anime, number=1, duration=24
        )
        cls.episode_2 = Episode.objects.create(
            anime=cls.anime, number=2, duration=25
        )
        cls.other_anime = Anime.objects.create(title="Other Anime", season=1)
        cls.other_episode = Episode.objects.create(
            anime=cls.other_anime, number=1, duration=12
        )

    def setUp(self):
        self.url = reverse(
            "anime_log:add_viewing_history", kwargs={"id": self.anime.pk}
        )

    def login(self):
        self.client.force_login(self.user)

    def payload(self, *episode_dates):
        return {
            "episode_ids": [str(episode.pk) for episode, _ in episode_dates],
            **{
                f"watched_date_{episode.pk}": watched_date
                for episode, watched_date in episode_dates
            },
        }

    def test_anonymous_get_and_post_redirect_without_saving(self):
        for method in (self.client.get, self.client.post):
            with self.subTest(method=method.__name__):
                response = method(self.url, self.payload((self.episode_1, "2026-08-01")))
                self.assertEqual(response.status_code, 302)
                self.assertIn(reverse("account:login"), response.url)
        self.assertFalse(ViewingHistory.objects.exists())

    def test_authenticated_post_requires_csrf_token(self):
        csrf_client = Client(enforce_csrf_checks=True)
        csrf_client.force_login(self.user)
        response = csrf_client.post(
            self.url, self.payload((self.episode_1, "2026-08-01"))
        )
        self.assertEqual(response.status_code, 403)
        self.assertFalse(ViewingHistory.objects.exists())

    def test_missing_anime_returns_404_for_authenticated_user(self):
        self.login()
        missing_url = reverse("anime_log:add_viewing_history", kwargs={"id": 999999})
        self.assertEqual(self.client.get(missing_url).status_code, 404)
        self.assertEqual(self.client.post(missing_url, {}).status_code, 404)

    def test_get_is_separate_page_with_database_content_and_no_selection(self):
        self.login()
        response = self.client.get(self.url)
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "anime_log/add_viewing_history.html")
        self.assertContains(response, self.anime.title)
        self.assertContains(response, "Season 2")
        self.assertContains(response, "Episode 1")
        self.assertContains(response, "25 min")
        self.assertContains(response, 'class="episode-checkbox"', count=2)
        self.assertNotContains(response, 'class="episode-checkbox" id="episode-1" type="checkbox" name="episode_ids" value="1" checked')
        self.assertFalse(ViewingHistory.objects.exists())

    def test_single_episode_is_saved_for_logged_in_user(self):
        self.login()
        response = self.client.post(
            self.url, self.payload((self.episode_1, "2026-08-03"))
        )
        history = ViewingHistory.objects.get()
        self.assertRedirects(
            response,
            reverse("anime_log:anime_detail", kwargs={"id": self.anime.pk}),
        )
        self.assertEqual(history.user, self.user)
        self.assertEqual(history.episode, self.episode_1)
        self.assertEqual(timezone.localtime(history.watched_at).date(), date(2026, 8, 3))

    def test_multiple_episodes_support_distinct_dates_and_ignore_posted_user(self):
        self.login()
        data = self.payload(
            (self.episode_1, "2026-07-31"),
            (self.episode_2, "2026-08-15"),
        )
        data["user"] = str(self.other_user.pk)
        response = self.client.post(self.url, data)
        self.assertEqual(response.status_code, 302)
        histories = ViewingHistory.objects.order_by("episode__number")
        self.assertEqual(list(histories.values_list("user", flat=True)), [self.user.pk] * 2)
        self.assertEqual(
            [timezone.localtime(item.watched_at).date() for item in histories],
            [date(2026, 7, 31), date(2026, 8, 15)],
        )

    def test_invalid_episode_submissions_do_not_save(self):
        self.login()
        cases = {
            "other anime": self.payload((self.other_episode, "2026-08-01")),
            "malformed": {"episode_ids": ["abc"], "watched_date_abc": "2026-08-01"},
            "missing": {"episode_ids": ["999999"], "watched_date_999999": "2026-08-01"},
            "duplicate": {
                "episode_ids": [str(self.episode_1.pk), str(self.episode_1.pk)],
                f"watched_date_{self.episode_1.pk}": "2026-08-01",
            },
            "unselected": {},
        }
        for name, data in cases.items():
            with self.subTest(name=name):
                response = self.client.post(self.url, data)
                self.assertEqual(response.status_code, 200)
                self.assertTrue(response.context["form"].errors)
                self.assertFalse(ViewingHistory.objects.exists())

    def test_invalid_or_missing_date_preserves_safe_values_and_rolls_back_batch(self):
        self.login()
        for bad_date in ("not-a-date", ""):
            with self.subTest(date=bad_date):
                response = self.client.post(self.url, self.payload(
                    (self.episode_1, "2026-08-10"),
                    (self.episode_2, bad_date),
                ))
                self.assertEqual(response.status_code, 200)
                self.assertContains(response, "Episode 2:")
                self.assertContains(response, 'value="2026-08-10"')
                self.assertContains(response, f'value="{self.episode_1.pk}" checked')
                self.assertFalse(ViewingHistory.objects.exists())

    @override_settings(TIME_ZONE="America/Los_Angeles", USE_TZ=True)
    def test_saved_date_does_not_shift_in_application_timezone(self):
        self.login()
        self.client.post(self.url, self.payload((self.episode_1, "2026-01-02")))
        history = ViewingHistory.objects.get()
        self.assertEqual(timezone.localtime(history.watched_at).date(), date(2026, 1, 2))
        self.assertEqual(timezone.localtime(history.watched_at).hour, 0)

    def test_success_message_redirect_and_refresh_do_not_resubmit(self):
        self.login()
        response = self.client.post(
            self.url, self.payload((self.episode_1, "2026-08-20")), follow=True
        )
        self.assertContains(response, "Successfully added 1 episode to your viewing history.")
        self.assertEqual(len(list(get_messages(response.wsgi_request))), 1)
        self.client.get(response.redirect_chain[-1][0])
        self.assertEqual(ViewingHistory.objects.count(), 1)

    def test_no_episode_state_disables_save_and_keeps_navigation(self):
        empty_anime = Anime.objects.create(title="Empty Anime", season=1)
        self.client.force_login(self.user)
        response = self.client.get(reverse(
            "anime_log:add_viewing_history", kwargs={"id": empty_anime.pk}
        ))
        self.assertContains(response, "No episodes are available for this anime.")
        self.assertContains(response, 'id="save-button" class="button save-button" type="submit" disabled')
        self.assertContains(response, reverse(
            "anime_log:anime_detail", kwargs={"id": empty_anime.pk}
        ), count=2)

    def test_detail_link_and_javascript_controls_are_wired(self):
        detail = self.client.get(reverse(
            "anime_log:anime_detail", kwargs={"id": self.anime.pk}
        ))
        self.assertContains(detail, self.url)
        self.login()
        response = self.client.get(self.url)
        for snippet in (
            'selectAll.indeterminate =',
            'date.disabled = !checkbox.checked',
            'selected.length === 0',
            '.querySelector(".watched-date").value = today',
            'form.addEventListener("submit"',
        ):
            self.assertContains(response, snippet)
