from django.urls import path
from . import views

app_name = "anime_log"
urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    path("search/", views.SearchResultView.as_view(), name="search_result"),
    path("anime/<int:id>/", views.AnimeDetailView.as_view(), name="anime_detail"),
    path("anime/<int:id>/history/add/", views.AddViewingHistoryView.as_view(), name="add_viewing_history"),
    path("history/<int:history_id>/edit/", views.EditViewingHistoryView.as_view(), name="edit_viewing_history"),
    path("history/<int:history_id>/delete/", views.DeleteViewingHistoryView.as_view(), name="delete_viewing_history"),
    path("<int:user_id>/", views.UserHomeView.as_view(), name="user_home"),
]
