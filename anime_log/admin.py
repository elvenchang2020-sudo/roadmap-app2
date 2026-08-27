from django.contrib import admin
from .models import Anime, Episode, ViewingHistory

class EpisodeInline(admin.TabularInline):
    model = Episode
    extra = 1

@admin.register(Anime)
class AnimeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "title",
        "season",
        "status",
    )

    search_fields = (
        "title",
    )

    list_filter = (
        "season",
        "status",
    )

    inlines = [
        EpisodeInline,
    ]

@admin.register(Episode)
class EpisodeAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "anime",
        "number",
        "duration",
    )

    search_fields = (
        "anime_title",
    )

    list_filter = (
        "anime",
    )

@admin.register(ViewingHistory)
class ViewingHistoryAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "episode",
        "watched_at",
    )

    search_fields = (
        "user_username",
        "episode_anime_title",
    )