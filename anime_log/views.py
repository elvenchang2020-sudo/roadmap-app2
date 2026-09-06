from datetime import datetime, time, timedelta

from django import forms
from django.contrib import messages
from django.contrib.auth.mixins import LoginRequiredMixin
from django.db import transaction
from django.db.models import Count
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.utils import timezone
from django.views import View

from .models import Anime, ViewingHistory


class HomeView(LoginRequiredMixin, View):
    login_url = reverse_lazy("account:login")

    def get(self, request):
        return redirect("anime_log:user_home", user_id=request.user.pk)


class UserHomeView(LoginRequiredMixin, View):
    login_url = reverse_lazy("account:login")

    def get(self, request, user_id):
        if request.user.pk != user_id:
            raise Http404
        histories = (
            ViewingHistory.objects.filter(user=request.user)
            .select_related("episode__anime")
        )
        return render(request, "anime_log/home.html", {"histories": histories})


class SearchResultView(View):
    def get(self, request):
        query = request.GET.get("q", "").strip()
        results = Anime.objects.none()
        if query:
            results = Anime.objects.filter(title__icontains=query).annotate(
                episode_count=Count("episodes")
            )
        return render(request, "anime_log/search_result.html", {
            "query": query, "has_query": bool(query), "results": results,
        })


class AnimeDetailView(View):
    def get(self, request, id):
        anime = get_object_or_404(Anime, id=id)
        return render(request, "anime_log/anime_detail.html", {"anime": anime})


class ViewingHistoryDateForm(forms.Form):
    watched_date = forms.DateField()


class EditViewingHistoryView(LoginRequiredMixin, View):
    login_url = reverse_lazy("account:login")

    def post(self, request, history_id):
        history = get_object_or_404(
            ViewingHistory, pk=history_id, user=request.user
        )
        form = ViewingHistoryDateForm(request.POST)
        if form.is_valid():
            history.watched_at = timezone.make_aware(
                datetime.combine(form.cleaned_data["watched_date"], time.min),
                timezone.get_default_timezone(),
            )
            history.save(update_fields=["watched_at"])
            messages.success(request, "Viewing date updated.")
        else:
            messages.error(request, "Please enter a valid watched date.")
        return redirect("anime_log:user_home", user_id=request.user.pk)


class DeleteViewingHistoryView(LoginRequiredMixin, View):
    login_url = reverse_lazy("account:login")

    def post(self, request, history_id):
        history = get_object_or_404(
            ViewingHistory, pk=history_id, user=request.user
        )
        history.delete()
        messages.success(request, "Viewing history deleted.")
        return redirect("anime_log:user_home", user_id=request.user.pk)


class ViewingHistoryForm(forms.Form):
    """Validate one batch without accepting a user identifier from the client."""

    episode_ids = forms.MultipleChoiceField(required=True)

    def __init__(self, *args, anime, episodes, **kwargs):
        super().__init__(*args, **kwargs)
        self.anime = anime
        self.episodes = list(episodes)
        self.episode_by_id = {str(episode.pk): episode for episode in self.episodes}
        self.fields["episode_ids"].choices = [
            (str(episode.pk), str(episode.number)) for episode in self.episodes
        ]
        self.watched_dates = {}
        self.date_errors = {}

    def clean_episode_ids(self):
        raw_ids = self.data.getlist("episode_ids")
        if len(raw_ids) != len(set(raw_ids)):
            raise forms.ValidationError("The same episode was selected more than once.")
        selected_ids = self.cleaned_data["episode_ids"]
        return [self.episode_by_id[episode_id] for episode_id in selected_ids]

    def clean(self):
        cleaned_data = super().clean()
        for episode in cleaned_data.get("episode_ids", []):
            value = self.data.get(f"watched_date_{episode.pk}", "")
            try:
                self.watched_dates[episode.pk] = forms.DateField().clean(value)
            except forms.ValidationError as error:
                self.date_errors[episode.pk] = error.messages[0]
                self.add_error(None, f"Episode {episode.number}: {error.messages[0]}")
        return cleaned_data


class AddViewingHistoryView(LoginRequiredMixin, View):
    login_url = reverse_lazy("account:login")

    def get_anime_and_episodes(self, id):
        anime = get_object_or_404(Anime, id=id)
        return anime, list(anime.episodes.order_by("number"))

    def get(self, request, id):
        anime, episodes = self.get_anime_and_episodes(id)
        form = ViewingHistoryForm(anime=anime, episodes=episodes)
        return self.render_page(request, anime, episodes, form)

    def post(self, request, id):
        anime, episodes = self.get_anime_and_episodes(id)
        form = ViewingHistoryForm(request.POST, anime=anime, episodes=episodes)
        if form.is_valid():
            histories = []
            app_timezone = timezone.get_default_timezone()
            for episode in form.cleaned_data["episode_ids"]:
                watched_date = form.watched_dates[episode.pk]
                # Midnight is a storage convention for a date-only viewing log;
                # it is not the episode's actual viewing time.
                watched_at = timezone.make_aware(
                    datetime.combine(watched_date, time.min), app_timezone
                )
                histories.append(ViewingHistory(
                    user=request.user, episode=episode, watched_at=watched_at,
                ))

            with transaction.atomic():
                ViewingHistory.objects.bulk_create(histories)

            count = len(histories)
            messages.success(
                request,
                f"Successfully added {count} episode{'s' if count != 1 else ''} "
                "to your viewing history.",
            )
            return redirect("anime_log:anime_detail", id=anime.id)
        return self.render_page(request, anime, episodes, form)

    def render_page(self, request, anime, episodes, form):
        today = timezone.localdate().isoformat()
        selected_ids = set()
        entered_dates = {}
        if form.is_bound:
            selected_ids = {
                value for value in form.data.getlist("episode_ids")
                if value in form.episode_by_id
            }
            entered_dates = {
                episode.pk: form.data.get(f"watched_date_{episode.pk}", today)
                for episode in episodes
            }
        episode_rows = [{
            "episode": episode,
            "selected": str(episode.pk) in selected_ids,
            "watched_date": entered_dates.get(episode.pk, today),
            "date_error": form.date_errors.get(episode.pk),
        } for episode in episodes]
        return render(request, "anime_log/add_viewing_history.html", {
            "anime": anime,
            "episode_rows": episode_rows,
            "form": form,
            "today": today,
        })

    def get_popular(request):
        # 计算过去7天的时间跨度
        seven_days_ago = timezone.now() - timedelta(days=7)

        popular_animes = (
            Anime.objects.filter(useranimelog__created_at__gte=seven_days_ago)
            .annotate(add_count=Count('useranimelog'))
            .order_by('-add_count')[:3]
        )

        if not popular_animes.exists():
            popular_animes = Anime.objects.annotate(
                add_count=Count('useranimelog')).order_by('-add_count')[:3]

        context = {"popular_animes": popular_animes}
        return render(request, "anime_log/home.html", context)