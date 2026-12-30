from django.contrib import admin

from .models import Genre, Movie, Review


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ("title", "genre", "release_year", "author", "featured")
    list_filter = ("genre", "featured")
    search_fields = ("title", "director")


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ("movie", "author", "rating")


admin.site.register(Genre)
