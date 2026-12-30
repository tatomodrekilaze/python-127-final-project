from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("genres/<int:genre_id>/", views.home, name="genre"),
    path("movies/add/", views.movie_create, name="movie_create"),
    path("movies/<int:pk>/", views.movie_detail, name="movie_detail"),
    path("movies/<int:pk>/edit/", views.movie_edit, name="movie_edit"),
    path("movies/<int:pk>/delete/", views.movie_delete, name="movie_delete"),
    path("movies/<int:pk>/like/", views.toggle_like, name="toggle_like"),
    path("reviews/<int:pk>/like/", views.review_like, name="review_like"),
    path("reviews/<int:pk>/reply/", views.review_reply, name="review_reply"),
]
